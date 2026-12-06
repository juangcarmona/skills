"""Verify and summarize the fourth experiment; never invoke models or execute candidates."""
from collections import Counter, defaultdict
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('prior_evidence', ROOT.parent / '2026-12-05-coverage-and-artifacts/summarize.py')
# During transient collection the prior experiment is two levels away.
if not SPEC.origin or not Path(SPEC.origin).exists():
    SPEC = importlib.util.spec_from_file_location('prior_evidence', ROOT.parents[1] / 'experiments/2026-12-05-coverage-and-artifacts/summarize.py')
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
read, digest, scores, gate, category = BASE.read, BASE.digest, BASE.scores, BASE.gate, BASE.category


def summarize(root=ROOT):
    manifest = read(root / 'manifest.json')
    for name, sha in {**manifest['frozen'], **manifest['grading_frozen'], **read(root / 'evidence-sha256.json')}.items():
        assert digest(root / name) == sha, name
    assert digest(root / 'review-recovery.md') == manifest['review_recovery']['amendment_sha256']
    assert digest(root / 'grading/4/packet.json') == manifest['review_recovery']['packet_sha256']
    bundles, cases = read(root / 'bundles.json'), {c['id']: c for c in read(root / 'cases.json')}
    rows = read(root / 'registry.json')
    assert len(rows) == 24 and len({r['trial_id'] for r in rows}) == 24
    assert len(cases) == 6 and len(bundles) == 6
    for b in bundles.values():
        assert hashlib.sha256(json.dumps(b['files'], sort_keys=True, separators=(',', ':')).encode()).hexdigest() == b['bundle_sha256']
        for name, content in b['instructions'].items():
            assert hashlib.sha256(content.encode()).hexdigest() == b['files'][name]
    mapping = read(root / 'grading/unblinding.json')
    assert len(mapping) == 36
    primaries, overlaps, all_reviews, calibration, grader_runs = {}, defaultdict(list), {}, [], []
    for slot, key in [('1', '1'), ('2', '2'), ('3', '4')]:
        folder = root / 'grading' / key
        invocation = read(folder / 'invocation.json')
        run = BASE.verify_context(folder, invocation['request_sha256'])
        assert run['observed_model'] == 'gpt-6.1-sol' and run['review_schema'] == 'pass'
        packet, reviews = read(folder / 'packet.json'), read(folder / 'reviews.json')
        assert len(reviews) == 12 and len({r['candidate_id'] for r in reviews}) == 12
        assert {r['candidate_id'] for r in reviews} == {c['candidate_id'] for c in packet}
        local_cal = []
        for review in reviews:
            ident = review['candidate_id']; info = mapping[ident]
            assert info['reviewer'] == slot
            quality, effective = scores(review)
            if info['role'] == 'calibration':
                c = dict(candidate_id=ident, reviewer=key, expected=info['expected_gate'], observed=gate(review))
                c['correct'] = c['expected'] == c['observed']; calibration.append(c); local_cal.append(c)
            else:
                c = next(c for c in packet if c['candidate_id'] == ident)
                r = next(r for r in rows if r['trial_id'] == info['trial_id'])
                assert c['response'] == (root / 'trials' / r['trial_id'] / 'response.txt').read_text()
                assert c['task'] == cases[r['case_id']]['task'] and c['case_criteria'] == cases[r['case_id']]['criteria']
                value = dict(candidate_id=ident, reviewer=key, gate=gate(review), quality_score=quality, effective_score=effective)
                if info['role'] == 'primary':
                    assert r['trial_id'] not in primaries
                    primaries[r['trial_id']] = value
                else: overlaps[r['trial_id']].append(value)
                all_reviews[ident] = review
        assert len(local_cal) == 2
        run['calibration_passed'] = all(c['correct'] for c in local_cal); grader_runs.append(run)
    assert len(primaries) == 24 and len(overlaps) == 6
    failed = read(root / 'grading/3/run.json')
    assert failed['review_schema'] == 'fail'
    assert read(root / 'grading/3/packet.json') == read(root / 'grading/4/packet.json')
    calibrated = {r['agent_task'].rsplit('_', 1)[-1]: r['calibration_passed'] for r in grader_runs}
    trials, agreement, generator_runs = [], [], []
    for r in rows:
        folder = root / 'trials' / r['trial_id']; run = BASE.verify_context(folder, r['request_sha256'])
        assert run['observed_model'] == r['requested_model'] and r['status'] == run['status'] == 'completed'
        assert digest(folder / 'response.txt') == r['response_sha256']
        b = bundles[r['skill'] + ':' + r['condition']]
        assert (r['skill_version'], r['bundle_sha256']) == (b['version'], b['bundle_sha256'])
        request = (folder / 'request.txt').read_text(); loaded = {}
        for path, content in re.findall(r'<skill-resource path="skills/([^\"]+)">\n(.*?)\n</skill-resource>', request, re.S):
            name, rel = path.split('/', 1); assert name == r['skill'] and rel not in loaded; loaded[rel] = content
        assert loaded == b['instructions'] and cases[r['case_id']]['task'] in request
        p = primaries[r['trial_id']]; disputed = False
        for other in overlaps[r['trial_id']]:
            assert p['reviewer'] != other['reviewer']
            differences = [g for g in BASE.GATES if all_reviews[p['candidate_id']]['gates'][g]['verdict'] != all_reviews[other['candidate_id']]['gates'][g]['verdict']]
            disputed = bool(differences) or disputed or not calibrated[other['reviewer']]
            agreement.append(dict(trial_id=r['trial_id'], primary=p, secondary=other, gate_disagreements=sorted(differences), quality_difference=other['quality_score'] - p['quality_score']))
        trials.append(dict(trial_id=r['trial_id'], case_id=r['case_id'], skill=r['skill'], version=r['skill_version'], bundle_sha256=r['bundle_sha256'], model=r['requested_model'], condition=r['condition'], population=cases[r['case_id']]['population'], primary=p, needs_adjudication=disputed, effective_score=None if disputed or not calibrated[p['reviewer']] else p['effective_score']))
        generator_runs.append(run)
    pairs, grouped = [], defaultdict(dict)
    for r in trials: grouped[(r['case_id'], r['model'])][r['condition']] = r
    assert len(grouped) == 12
    for (case_id, model), group in sorted(grouped.items()):
        assert set(group) == {'old', 'new'}
        old, new = group['old'], group['new']; delta = BASE.delta(old['effective_score'], new['effective_score'])
        pairs.append(dict(case_id=case_id, skill=old['skill'], model=model, population=old['population'], old_trial=old['trial_id'], new_trial=new['trial_id'], old=old['effective_score'], new=new['effective_score'], delta=delta, outcome=category(delta)))
    usage = []
    for role, runs in [('generator', generator_runs), ('reviewer', grader_runs + [failed])]:
        assert all('usage' in r for r in runs)
        usage.append(dict(role=role, sessions=len(runs), tokens={k: sum(r['usage'].get(k, 0) for r in runs) for k in sorted(set().union(*(r['usage'] for r in runs)))}, duration_ms=sum(t['duration_ms'] for r in runs for t in r['turns']), runtime_versions=sorted({r['cli_version'] for r in runs}), exact_revision=None, monetary_cost=None))
    conditions = {condition: dict(attempts=12, primary_gates=dict(Counter(r['primary']['gate'] for r in trials if r['condition'] == condition)), effective_scores=dict(Counter(str(r['effective_score']) for r in trials if r['condition'] == condition))) for condition in ['old', 'new']}
    populations = {pop: dict(Counter(p['outcome'] for p in pairs if p['population'] == pop)) for pop in ['published-regression', 'fresh-author-designed']}
    return dict(review_recovery=manifest['review_recovery'], failed_reviewer_contexts=1, attempts=24, unique_cases=6, paired_comparisons=12, conditions=conditions, outcomes=dict(Counter(p['outcome'] for p in pairs)), populations=populations, calibration=calibration, independent_rerating=agreement, pairs=pairs, trials=trials, usage=usage, old_source_commit=manifest['old_source_commit'], candidate_source_commit=manifest['candidate_source_commit'])


if __name__ == '__main__':
    result = summarize()
    if '--write' in sys.argv:
        (ROOT / 'results.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    elif (ROOT / 'results.json').exists():
        assert result == read(ROOT / 'results.json')
    print(json.dumps({k: result[k] for k in ['attempts', 'outcomes', 'conditions', 'populations']}, indent=2))
