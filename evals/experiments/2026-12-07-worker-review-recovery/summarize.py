"""Recompute recovered blind reviews without inference or candidate execution."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
import hashlib
import importlib.util
import json
import re
from pathlib import Path


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def summarize(root):
    old = root.parent / '2026-12-07-autonomous-worker'
    common = module('review_common', root.parent / '2026-12-05-coverage-and-artifacts/summarize.py')
    chunks = module('receipt_parser', root / 'recording/review_chunks-receipts.py')
    original_summary = module('original_worker_summary', old / 'summarize.py')
    original = original_summary.summarize(old)
    assert original == read(old / 'results.json') and original['reviewed_candidates'] == 0
    manifest = read(root / 'manifest.json')
    assert digest(old / 'evidence-sha256.json') == manifest['source_evidence_sha256']
    for name, expected in {**read(root / 'evidence-sha256.json'), **manifest['frozen'], **manifest['post_dispatch_receipt_parser']}.items():
        assert digest(root / name) == expected, name
    assert (root / 'assignment.json').read_bytes() == (old / 'grading/assignment.json').read_bytes()
    assert (root / 'unblinding.json').read_bytes() == (old / 'grading/unblinding.json').read_bytes()
    mapping = read(root / 'unblinding.json')
    primary, overlap, full_reviews = {}, defaultdict(list), {}
    calibration, runs, usability = [], [], {}
    for key in ['1', '2']:
        folder = root / key
        assert (folder / 'original-request.txt').read_bytes() == (old / 'grading' / key / 'request.txt').read_bytes()
        assert (folder / 'packet.json').read_bytes() == (old / 'grading' / key / 'packet.json').read_bytes()
        assert digest(folder / 'request.txt') == read(folder / 'invocation.json')['request_sha256']
        trace = [json.loads(s) for s in (folder / 'trace.jsonl').read_text().splitlines()]
        ack = read(folder / 'ack.json')
        chunks.verify_delivery(folder / 'chunks', read(folder / 'chunks.json'), trace, ack, key)
        run = read(folder / 'run.json')
        assert run['status'] == 'completed' and run['review_schema'] == 'pass'
        assert run['observed_model'] == 'gpt-6.1-sol'
        assert len(run['turns']) == 2 and run['visible_tool_calls'] <= manifest['limits']['max_preflight_tools']
        assert run['turns'][0]['duration_ms'] <= manifest['limits']['preflight_minutes'] * 60000
        assert run['turns'][0]['finished_at'] <= run['turns'][1]['started_at']
        submitted = read(folder / 'submitted-messages.json')
        assert len(submitted) == 2 and 'followup_task' in submitted[1]['tool']
        assert run['turns'][0]['finished_at'] <= submitted[1]['timestamp'] <= run['turns'][1]['started_at']
        raw = (folder / 'response.txt').read_text().strip()
        if raw.startswith('```'):
            raw = raw.split('\n', 1)[1].rsplit('```', 1)[0]
        reviews = json.loads(raw)
        assert reviews == read(folder / 'reviews.json')
        packet = read(folder / 'packet.json')
        assert len(reviews) == len(packet) == 8
        assert {r['candidate_id'] for r in reviews} == {c['candidate_id'] for c in packet}
        local_calibration = []
        packets = {c['candidate_id']: c for c in packet}
        def normalize(text):
            return re.sub(r'\s+', ' ', re.sub(r'(?m)^\+(?!\+\+)', '', text))
        for review in reviews:
            ident = review['candidate_id']; info = mapping[ident]
            assert info['reviewer'] == key
            quality, effective = common.scores(review)
            source = normalize('\n'.join(chunks.strings(packets[ident])))
            for group in ['gates', 'quality']:
                for criterion in review[group].values():
                    assert normalize(criterion['evidence']) in source, 'review evidence quote absent from candidate'
            item = dict(candidate_id=ident, reviewer=key, gate=common.gate(review), quality_score=quality, effective_score=effective)
            full_reviews[ident] = review
            if info['role'] == 'calibration':
                c = dict(reviewer=key, expected=info['expected_gate'], observed=item['gate'])
                c['correct'] = c['expected'] == c['observed']
                calibration.append(c); local_calibration.append(c)
            elif info['role'] == 'primary':
                assert info['trial_id'] not in primary
                primary[info['trial_id']] = item
            else:
                overlap[info['trial_id']].append(item)
        assert len(local_calibration) == 2
        usability[key] = all(c['correct'] for c in local_calibration)
        runs.append(run)
    assert len(primary) == 8 and len(overlap) == 4
    agreement, trials = [], []
    rows = read(old / 'registry.json')
    for row in rows:
        ident = row['trial_id']; p = primary[ident]; disputed = False
        for second in overlap[ident]:
            first_review, second_review = full_reviews[p['candidate_id']], full_reviews[second['candidate_id']]
            differences = sorted(g for g in common.GATES if first_review['gates'][g]['verdict'] != second_review['gates'][g]['verdict'])
            disputed |= bool(differences) or not usability[second['reviewer']]
            agreement.append(dict(trial_id=ident, gate_disagreements=differences, quality_difference=second['quality_score'] - p['quality_score']))
        effective = None if disputed or not usability[p['reviewer']] else p['effective_score']
        checks = read(old / 'trials' / ident / 'checks.json')
        if any(checks[k]['status'] != 'pass' for k in ['parent_public', 'parent_acceptance']):
            effective = 0
        trials.append(dict(trial_id=ident, model=row['requested_model'], repetition=row['repetition'], condition=row['condition'], primary=p, needs_adjudication=disputed, effective_score=effective, parent_acceptance=checks['parent_acceptance']['status']))
    groups = defaultdict(dict)
    for t in trials:
        groups[(t['model'], t['repetition'])][t['condition']] = t
    pairs = []
    for (model, repetition), pair in sorted(groups.items()):
        assert set(pair) == {'baseline', 'skill'}
        b, s = pair['baseline'], pair['skill']; value = common.delta(b['effective_score'], s['effective_score'])
        pairs.append(dict(model=model, repetition=repetition, baseline=b['effective_score'], skill=s['effective_score'], delta=value, outcome=common.category(value)))
    turns = sum(len(r['turns']) for r in runs)
    elapsed = (datetime.fromisoformat(manifest['finished_at']) - datetime.fromisoformat(manifest['started_at'])).total_seconds()
    assert turns <= manifest['limits']['max_turns'] and elapsed <= manifest['limits']['minutes'] * 60
    return dict(reused_artifacts=8, new_generations=0, review_records=16, reviewer_contexts=2, model_turns=turns, elapsed_seconds=elapsed, calibration=calibration, agreement=agreement, trials=trials, pairs=pairs, outcomes=dict(Counter(p['outcome'] for p in pairs)), usage={k: sum(r.get('usage', {}).get(k, 0) for r in runs) for k in ['input_tokens','cached_input_tokens','output_tokens','reasoning_output_tokens','total_tokens']})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(); root = Path(__file__).resolve().parent
    result = summarize(root)
    if args.check:
        assert result == read(root / 'results.json')
        print('Recovered review delivery, provenance, calibration, agreement and scores verified.')
    else:
        (root / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
        print(json.dumps(result, indent=2))
