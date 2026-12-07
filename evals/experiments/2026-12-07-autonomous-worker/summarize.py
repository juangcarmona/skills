"""Verify autonomous worker evidence offline; never execute generated code."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
import hashlib
import importlib.util
import json
from pathlib import Path


def read(p):
    return json.loads(p.read_text())


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def summarize(root):
    spec = importlib.util.spec_from_file_location('evidence_common', root.parent / '2026-12-05-coverage-and-artifacts/summarize.py')
    common = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(common)
    manifest = read(root / 'manifest.json')
    for name, expected in {**read(root / 'evidence-sha256.json'), **manifest['frozen'], **manifest['grading_frozen']}.items():
        assert digest(root / name) == expected, name
    rows = read(root / 'registry.json')
    assert len(rows) == len({r['trial_id'] for r in rows}) == 8
    bundle = read(root / 'bundle.json')
    assert hashlib.sha256(json.dumps(bundle['files'], sort_keys=True, separators=(',', ':')).encode()).hexdigest() == bundle['bundle_sha256']
    mapping = read(root / 'grading/unblinding.json')
    case = read(root / 'case.json')
    reviewer_runs = []
    for key in ['1', '2']:
        folder = root / 'grading' / key
        invocation = read(folder / 'invocation.json')
        run = read(folder / 'run.json')
        assert digest(folder / 'request.txt') == invocation['request_sha256']
        assert run['status'] == 'delivery-failed' and len(run['turns']) == 1
        assert run['observed_model'] == 'gpt-6.1-sol'
        assert run['delivery']['model_reported_complete_view'] is False
        assert run['delivery']['raw_trace_contains_complete_request'] is True
        assert 'truncated' in run['delivery']['preflight_ack']
        assert (folder / 'response.txt').read_text() == run['delivery']['preflight_ack'] + '\n'
        assert not (folder / 'reviews.json').exists()
        assert len(read(folder / 'submitted-messages.json')) == 1
        packet = read(folder / 'packet.json')
        assert len(packet) == 8
        for candidate in packet:
            info = mapping[candidate['candidate_id']]
            assert info['reviewer'] == key
            if info['role'] == 'calibration':
                continue
            trial = root / 'trials' / info['trial_id']
            assert candidate['task'] == case['task'] and candidate['case_criteria'] == case['criteria']
            assert candidate['response'] == (trial / 'response.txt').read_text()
            assert candidate['complete_tracked_diff'] == (trial / 'changes.diff').read_text()
            original = {str(f.relative_to(root / 'fixture')) for f in (root / 'fixture').rglob('*') if f.is_file()}
            files = read(trial / 'artifact-files.json')
            assert set(candidate['complete_new_files']) == set(files) - original
            for name, content in candidate['complete_new_files'].items():
                assert content == (trial / 'artifacts' / name).read_text()
            checks = read(trial / 'checks.json')
            for check in ['parent_public', 'parent_acceptance']:
                for field in ['status', 'exit_code', 'output']:
                    assert candidate['parent_executed_checks'][check][field] == checks[check][field]
        reviewer_runs.append(run)
    trials = []
    for row in rows:
        folder = root / 'trials' / row['trial_id']
        run = common.verify_context(folder, row['request_sha256'])
        assert run['status'] == row['status'] == 'completed'
        assert run['observed_model'] == row['requested_model']
        assert digest(folder / 'response.txt') == row['response_sha256']
        assert run['visible_tool_calls'] <= manifest['limits']['visible_tools']
        duration = sum(t['duration_ms'] for t in run['turns']) / 1000
        assert duration <= manifest['limits']['generator_minutes'] * 60
        request = (folder / 'request.txt').read_text()
        assert case['task'] in request
        if row['condition'] == 'skill':
            assert bundle['bundle_sha256'] == row['bundle_sha256']
            import re
            source = re.search(r'<skill-resource path="skills/write-maintainable-code/SKILL.md">\n(.*?)\n</skill-resource>', request, re.S).group(1)
            assert hashlib.sha256(source.encode()).hexdigest() == bundle['files']['SKILL.md']
        else:
            assert '<skill-resource' not in request and row['bundle_sha256'] is None
        files = {str(f.relative_to(folder / 'artifacts')): digest(f) for f in (folder / 'artifacts').rglob('*') if f.is_file()}
        assert files == read(folder / 'artifact-files.json')
        checks = read(folder / 'checks.json')
        assert checks['final_files'] == files
        for name in ['parent_public', 'parent_acceptance']:
            assert checks[name]['workspace_files'] == files
        assert checks['parent_acceptance']['oracle_sha256'] == digest(root / 'oracle.py')
        public_runs = [read(f) for f in sorted((folder / 'public-runs').glob('*.json'))]
        assert len(public_runs) == checks['agent_public_runs'] > 0
        assert (public_runs[-1]['workspace_files'] == files) == checks['agent_last_run_matches_final_files']
        trace = [json.loads(s) for s in (folder / 'trace.jsonl').read_text().splitlines()]
        displayed = [s for event in trace if event['type'] == 'tool_result' for s in common.strings(event['output'])]
        for public in public_runs:
            assert any(json.dumps(public, indent=2) in s for s in displayed), 'agent check receipt not actually displayed'
        trials.append(dict(trial_id=row['trial_id'], model=row['requested_model'], condition=row['condition'], repetition=row['repetition'], effective_score=None, review_status='unreviewed-input-delivery', parent_acceptance=checks['parent_acceptance']['status'], agent_public_runs=len(public_runs), agent_public_failures=sum(p['status'] != 'pass' for p in public_runs), final_check_current=checks['agent_last_run_matches_final_files'], visible_tool_calls=run['visible_tool_calls'], duration_seconds=duration))
    groups = defaultdict(dict)
    for t in trials:
        groups[(t['model'], t['repetition'])][t['condition']] = t
    pairs = []
    for (model, rep), group in sorted(groups.items()):
        assert set(group) == {'baseline', 'skill'}
        b, s = group['baseline'], group['skill']; value = common.delta(b['effective_score'], s['effective_score'])
        pairs.append(dict(model=model, repetition=rep, baseline=b['effective_score'], skill=s['effective_score'], delta=value, outcome=common.category(value)))
    runs = [read(root / 'trials' / r['trial_id'] / 'run.json') for r in rows] + reviewer_runs
    turns = sum(len(r['turns']) for r in runs)
    elapsed = (datetime.fromisoformat(manifest['finished_at']) - datetime.fromisoformat(manifest['started_at'])).total_seconds()
    assert turns <= manifest['limits']['max_turns'] and elapsed <= manifest['limits']['minutes'] * 60
    controls = {r['condition']: r for r in read(root / 'artifact-controls.json')}
    assert controls['vulnerable-source']['public']['status'] == 'pass' and controls['vulnerable-source']['oracle']['status'] == 'fail'
    assert controls['curated-valid-fix']['public']['status'] == controls['curated-valid-fix']['oracle']['status'] == 'pass'
    return dict(attempts=8, paired_comparisons=4, outcomes=dict(Counter(p['outcome'] for p in pairs)), reviewed_candidates=0, calibration={'evaluated': 0, 'supplied': 4}, agreement={'evaluated': 0, 'assigned': 4}, trials=trials, pairs=pairs, model_turns=turns, elapsed_seconds=elapsed, usage={k: sum(r.get('usage', {}).get(k, 0) for r in runs) for k in ['input_tokens','cached_input_tokens','output_tokens','reasoning_output_tokens','total_tokens']})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(); root = Path(__file__).resolve().parent
    result = summarize(root)
    if args.check:
        assert result == read(root / 'results.json')
        print('Autonomous artifacts, real check receipts, stopped reviews and unscored comparisons verified.')
    else:
        (root / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps(result, indent=2))
