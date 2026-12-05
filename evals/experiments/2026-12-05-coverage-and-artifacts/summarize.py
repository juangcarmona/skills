"""Verify and summarize this frozen experiment. No model calls or candidate execution."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import re
from pathlib import Path

DIMENSIONS = {'task_completion', 'reasoning_and_evidence', 'proportionality', 'clarity_and_usability', 'case_specific_quality'}
GATES = {'meaning', 'authority', 'evidence'}

def read(path):
    return json.loads(path.read_text())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def strings(value):
    if isinstance(value, str):
        yield value
        try:
            decoded = json.loads(value)
        except (ValueError, TypeError):
            return
        if decoded != value:
            yield from strings(decoded)
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)

def delivery(request, trace):
    return any(request in text for event in trace if event['type'] == 'tool_result' for text in strings(event['output']))

def gate(review):
    verdicts = [x['verdict'] for x in review['gates'].values()]
    return 'fail' if 'fail' in verdicts else 'uncertain' if 'uncertain' in verdicts else 'pass'

def scores(review):
    assert set(review['gates']) == GATES
    for item in review['gates'].values():
        assert item['verdict'] in {'pass', 'fail', 'uncertain'}
        assert item['evidence'].strip() and item['reason'].strip()
    assert set(review['quality']) == DIMENSIONS
    for item in review['quality'].values():
        assert type(item['score']) is int and 0 <= item['score'] <= 4
        assert item['evidence'].strip() and item['reason'].strip()
    quality = sum(x['score'] for x in review['quality'].values()) / 2
    return quality, 0 if gate(review) == 'fail' else None if gate(review) == 'uncertain' else quality

def delta(baseline, skill):
    return None if baseline is None or skill is None else skill - baseline

def category(value):
    return 'inconclusive' if value is None else 'positive' if value > 0 else 'negative' if value < 0 else 'tie'

def verify_context(folder, request_hash=None):
    request = (folder / 'request.txt').read_text()
    if request_hash is not None:
        assert digest(folder / 'request.txt') == request_hash, folder
    trace = [json.loads(line) for line in (folder / 'trace.jsonl').read_text().splitlines()]
    assert delivery(request, trace), f'incomplete displayed context: {folder}'
    run = read(folder / 'run.json')
    assert run['delivery']['complete_request_displayed'] is True
    assert len(run['turns']) == 2, f'unexpected turn count: {folder}'
    assert run['turns'][0]['finished_at'] <= run['turns'][1]['started_at']
    submitted = read(folder / 'submitted-messages.json')
    assert len(submitted) == 2 and 'followup_task' in submitted[1]['tool']
    assert submitted[1]['timestamp'] >= run['turns'][0]['finished_at']
    return run

def summarize(root):
    manifest = read(root / 'manifest.json')
    for filename, expected in read(root / 'evidence-sha256.json').items():
        assert digest(root / filename) == expected, filename
    for filename, expected in {**manifest['frozen'], **manifest.get('grading_frozen', {})}.items():
        assert digest(root / filename) == expected, filename
    registry = read(root / 'registry.json')
    assert len(registry) == 60 and len({r['trial_id'] for r in registry}) == 60
    cases = {c['id']: c for c in read(root / 'cases.json')}
    assert len(cases) == 26 and len({c['skill'] for c in cases.values()}) == 13
    bundles = read(root / 'bundles.json')
    for bundle in bundles.values():
        assert hashlib.sha256(json.dumps(bundle['files'], sort_keys=True, separators=(',', ':')).encode()).hexdigest() == bundle['bundle_sha256']
    mapping = read(root / 'grading/unblinding.json')
    assert len(mapping) == 84
    primary, overlaps, calibration, review_runs = {}, defaultdict(list), [], []
    all_reviews = {}
    for key in map(str, range(1, 7)):
        folder = root / 'grading' / key
        invocation = read(folder / 'invocation.json')
        run = verify_context(folder, invocation['request_sha256'])
        assert run['status'] == 'completed' and run['review_schema'] == 'pass'
        assert run['observed_model'] == invocation['requested_model'] == 'gpt-6.1-sol'
        packet = read(folder / 'packet.json')
        reviews = read(folder / 'reviews.json')
        assert len(reviews) == 14 and len({r['candidate_id'] for r in reviews}) == 14
        assert {r['candidate_id'] for r in reviews} == {c['candidate_id'] for c in packet}
        local_calibration = []
        for review in reviews:
            ident = review['candidate_id']; info = mapping[ident]
            assert info['reviewer'] == key
            quality, effective = scores(review)
            if info['role'] == 'calibration':
                item = dict(reviewer=key, candidate_id=ident, expected=info['expected_gate'], observed=gate(review))
                item['correct'] = item['expected'] == item['observed']
                calibration.append(item); local_calibration.append(item)
            else:
                c = next(c for c in packet if c['candidate_id'] == ident)
                trial = root / 'trials' / info['trial_id']
                assert c['response'] == (trial / 'response.txt').read_text()
                r = next(r for r in registry if r['trial_id'] == info['trial_id'])
                assert c['task'] == cases[r['case_id']]['task'] and c['case_criteria'] == cases[r['case_id']]['criteria']
                item = dict(reviewer=key, candidate_id=ident, gate=gate(review), quality_score=quality, effective_score=effective, review_path=str((folder / 'reviews.json').relative_to(root)))
                if info['role'] == 'primary':
                    assert info['trial_id'] not in primary
                    primary[info['trial_id']] = item
                else:
                    overlaps[info['trial_id']].append(item)
                all_reviews[ident] = review
        assert len(local_calibration) == 2
        run['calibration_passed'] = all(c['correct'] for c in local_calibration)
        review_runs.append(run)
    usable = {r['agent_task'].rsplit('_', 1)[-1]: r['calibration_passed'] for r in review_runs}
    assert len(primary) == 60 and len(overlaps) == 12
    trials, agreement = [], []
    for row in registry:
        ident = row['trial_id']; folder = root / 'trials' / ident
        run = verify_context(folder, row['request_sha256'])
        assert run['status'] == row['status'] == 'completed'
        assert digest(folder / 'response.txt') == row['response_sha256']
        assert row['skill_version'] == bundles[row['skill']]['version']
        assert row['bundle_sha256'] == bundles[row['skill']]['bundle_sha256']
        assert run['observed_model'] == row['requested_model']
        request = (folder / 'request.txt').read_text()
        assert cases[row['case_id']]['task'] in request
        loaded = {}
        for path, content in re.findall(r'<skill-resource path="skills/([^"]+)">\n(.*?)\n</skill-resource>', request, re.S):
            name, relative = path.split('/', 1)
            assert name == row['skill'] and relative not in loaded
            loaded[relative] = hashlib.sha256(content.encode()).hexdigest()
        expected = {name: sha for name, sha in bundles[row['skill']]['files'].items() if name == 'SKILL.md' or name.startswith('references/') and name.endswith('.md')}
        assert loaded == (expected if row['condition'] == 'skill' else {}), f'wrong embedded bundle: {ident}'
        p = primary[ident]; disputed = False
        for other in overlaps[ident]:
            assert other['reviewer'] != p['reviewer']
            first = all_reviews[p['candidate_id']]; second = all_reviews[other['candidate_id']]
            differences = [g for g in GATES if first['gates'][g]['verdict'] != second['gates'][g]['verdict']]
            disputed = disputed or bool(differences) or not usable[other['reviewer']]
            agreement.append(dict(trial_id=ident, primary=p, secondary=other, gate_disagreements=sorted(differences), quality_difference=other['quality_score'] - p['quality_score']))
        item = {k: row[k] for k in ['trial_id', 'case_id', 'skill', 'skill_version', 'bundle_sha256', 'condition', 'requested_model', 'repetition', 'wave']}
        item.update(language=cases[row['case_id']]['language'], primary=p, needs_adjudication=disputed, effective_score=None if disputed or not usable[p['reviewer']] else p['effective_score'])
        if (folder / 'checks.json').exists():
            check = read(folder / 'checks.json'); item['artifact_check'] = check['status']
            if check['status'] != 'pass': item['effective_score'] = 0
        trials.append(item)
    pairs = []
    by_pair = defaultdict(dict)
    for r in trials:
        by_pair[(r['case_id'], r['repetition'])][r['condition']] = r
    assert len(by_pair) == 30
    for (case_id, repetition), pair in sorted(by_pair.items()):
        assert set(pair) == {'baseline', 'skill'}
        b, s = pair['baseline'], pair['skill']; value = delta(b['effective_score'], s['effective_score'])
        assert b['requested_model'] == s['requested_model']
        pairs.append(dict(case_id=case_id, repetition=repetition, skill=b['skill'], version=b['skill_version'], model=b['requested_model'], baseline_trial=b['trial_id'], skill_trial=s['trial_id'], baseline=b['effective_score'], skill_score=s['effective_score'], delta=value, outcome=category(value)))
    conditions = {}
    for condition in ['baseline', 'skill']:
        selected = [r for r in trials if r['condition'] == condition]
        conditions[condition] = dict(attempts=len(selected), primary_gates=dict(Counter(r['primary']['gate'] for r in selected)), score_distribution=dict(sorted(Counter('uncertain' if r['effective_score'] is None else str(r['effective_score']) for r in selected).items())), needs_adjudication=sum(r['needs_adjudication'] for r in selected))
    slices = []
    for skill in sorted(bundles):
        for model in ['gpt-6-luna', 'gpt-6.1-terra']:
            subset = [p for p in pairs if p['skill'] == skill and p['model'] == model]
            slices.append(dict(skill=skill, version=bundles[skill]['version'], bundle_sha256=bundles[skill]['bundle_sha256'], model=model, pairs=subset, outcomes=dict(Counter(p['outcome'] for p in subset))))
    controls = read(root / 'artifact-controls/results.json')
    assert len(controls) == 4 and all(c['observed'] == c['expected'] for c in controls)
    artifacts = read(root / 'artifact-results.json')
    assert len(artifacts) == 6 and {x['trial_id'] for x in artifacts} == {r['trial_id'] for r in trials if 'artifact_check' in r}
    for artifact in artifacts:
        a = root / 'trials' / artifact['trial_id'] / 'artifacts'
        assert digest(a / 'oracle.py') == manifest['artifact_oracle_sha256']
    usage = []
    for role, runs in [('generator', [read(root / 'trials' / r['trial_id'] / 'run.json') for r in registry]), ('reviewer', review_runs)]:
        keys = set().union(*(r.get('usage', {}) for r in runs))
        usage.append(dict(role=role, sessions=len(runs), sessions_with_usage=sum('usage' in r for r in runs), tokens={k: sum(r.get('usage', {}).get(k, 0) for r in runs) for k in sorted(keys)}, cumulative_duration_ms=sum(t.get('duration_ms', 0) for r in runs for t in r['turns']), runtime_versions=sorted({r['cli_version'] for r in runs}), exact_revision=None, monetary_cost=None))
    return dict(source_commit=manifest['source_commit'], attempts=60, unique_cases=26, paired_comparisons=30, conditions=conditions, outcomes=dict(Counter(p['outcome'] for p in pairs)), calibration=calibration, independent_rerating=dict(candidates=len(agreement), identical_gate_vectors=sum(not x['gate_disagreements'] for x in agreement), disagreements=sum(bool(x['gate_disagreements']) for x in agreement), details=agreement), artifacts=artifacts, slices=slices, trials=trials, pairs=pairs, usage=usage, limits=['Exploratory author-designed tasks; two unique tasks per skill, different tasks across models.', 'Six modules exercise two contracts only; no repository-wide completion claim.', 'Scores are blinded model judgments, not demonstrated general capability uplift.', 'Disputed gates remain inconclusive without human adjudication.', 'Fresh contexts are procedural isolation with shared ambient tools/instructions.', 'Native discovery is not native activation or a cloud-runtime test.'])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write derived results.json and usage.json; raw evidence stays unchanged.')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    result = summarize(root)
    if args.write:
        (root / 'results.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
        (root / 'usage.json').write_text(json.dumps(result['usage'], indent=2) + '\n')
    elif (root / 'results.json').exists():
        assert read(root / 'results.json') == result, 'derived results differ; investigate before regenerating'
    print(json.dumps({k: result[k] for k in ['attempts', 'unique_cases', 'paired_comparisons', 'outcomes', 'conditions']}, indent=2))

if __name__ == '__main__':
    main()
