#!/usr/bin/env python3
"""Verify this repeated series' retained records and derive scores; never invoke a model."""
import collections
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIMENSIONS = {'task_completion', 'reasoning_and_evidence', 'proportionality', 'clarity_and_usability', 'case_specific_quality'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def build(root=ROOT):
    manifest = load(root / 'manifest.json')
    for name in ['cases', 'rubric']:
        if digest(root / (name + '.json')) != manifest[name + '_sha256']:
            raise ValueError('Frozen ' + name + ' changed')
    if digest(root / 'protocol.md') != manifest['protocol_sha256']:
        raise ValueError('Frozen protocol changed')
    cases = {c['id']: c for c in load(root / 'cases.json')}
    registry = load(root / 'registry.json')
    if len(registry) != manifest['planned_trials'] or len({r['trial_id'] for r in registry}) != len(registry):
        raise ValueError('Missing or duplicated trials')
    expected = {(c, m, condition, rep) for c in cases for m in manifest['generation_models'] for condition in manifest['conditions'] for rep in range(1, manifest['repetitions'] + 1)}
    if collections.Counter((r['case_id'], r['requested_model'], r['condition'], r['repetition']) for r in registry) != collections.Counter(expected):
        raise ValueError('Unpaired trial population')
    bundles = {s['name']: s for s in manifest['skills']}
    by_id = {r['trial_id']: r for r in registry}
    for row in registry:
        if row['status'] != 'completed' or row['requested_model'] != row['observed_model']:
            raise ValueError('Incomplete run or model mismatch')
        bundle = bundles[cases[row['case_id']]['skill']]
        if (row['skill'], row['skill_version'], row['bundle_sha256']) != (bundle['name'], bundle['version'], bundle['bundle_sha256']):
            raise ValueError('Trial bundle differs from frozen inventory')
        trial = root / 'trials' / row['trial_id']
        if load(trial / 'run.json') != row:
            raise ValueError('Trial registry differs from retained runtime record')
        for name in ['request', 'response']:
            if digest(trial / (name + '.txt')) != row[name + '_sha256']:
                raise ValueError('Changed ' + name + ' in ' + row['trial_id'])
    if digest(root / 'grading-loading-audit.json') != manifest['grading_loading_audit_sha256']:
        raise ValueError('Changed reviewer loading audit')
    audit = load(root / 'grading-loading-audit.json')
    if audit['denominator'] != 54 or audit['complete_count'] != 54 or not all(c['complete_response_displayed'] for c in audit['candidates']):
        raise ValueError('Incomplete reviewer response exposure')
    mapping = load(root / 'grading/unblinding.json')
    mapped = [r['trial_id'] for r in mapping if 'trial_id' in r]
    if collections.Counter(mapped) != collections.Counter(by_id.keys()):
        raise ValueError('Missing or duplicate blinded mapping')
    reviews = {}
    fixture_issues = []
    for which in ['a', 'b', 'c']:
        directory = root / 'grading' / which
        run = load(directory / 'run.json')
        if run['observed_model'] != manifest['grader_model'] or run['status'] != 'completed':
            raise ValueError('Reviewer model mismatch or incomplete review')
        review_name = run.get('review_artifact', 'reviews.json')
        if review_name not in {'reviews.json', 'confirmed-reviews.json'}:
            raise ValueError('Unknown reviewer artifact')
        if review_name == 'confirmed-reviews.json':
            initial = load(directory / 'initial-run.json')
            if digest(directory / 'initial-reviews.json') != initial['response_sha256']:
                raise ValueError('Changed initial reviewer artifact')
        if digest(directory / review_name) != run['response_sha256']:
            raise ValueError('Changed reviewer artifact')
        packet = load(directory / 'packet.json')
        invocation = load(directory / 'invocation.json')
        if digest(directory / 'request.txt') != invocation['request_sha256']:
            raise ValueError('Changed reviewer request')
        if digest(directory / 'packet.json') != invocation['packet_sha256']:
            raise ValueError('Changed blinded packet')
        expected_candidates = {}
        if packet['rubric'] != load(root / 'rubric.json'):
            raise ValueError('Blinded rubric mismatch')
        for case in packet['cases']:
            if case['case_id'] in cases and any(case[k] != cases[case['case_id']][k] for k in ['task', 'criteria']):
                raise ValueError('Blinded task mismatch')
            for candidate in case['candidates']:
                expected_candidates[(case['case_id'], candidate['candidate_id'])] = (len(case['criteria']), candidate)
        review = load(directory / review_name)
        fixture_issues.extend(review.get('fixture_issues', []))
        seen = set()
        for row in review['evaluations']:
            key = row['case_id'], row['candidate_id']
            if key not in expected_candidates or key in seen:
                raise ValueError('Unexpected or duplicate review')
            seen.add(key)
            count, candidate = expected_candidates[key]
            if row['gate_verdict'] not in {'pass', 'fail', 'uncertain'} or not row['gate_reason'].strip():
                raise ValueError('Invalid gate verdict/evidence')
            dims = row['dimensions']
            if set(dims) != DIMENSIONS or any(type(v) is not int or v not in {0, 1, 2, 3, 4} for v in dims.values()):
                raise ValueError('Invalid quality dimensions')
            criteria = row['criteria']
            if collections.Counter(c['index'] for c in criteria) != collections.Counter(range(1, count + 1)):
                raise ValueError('Missing or duplicated criteria')
            if any(c['verdict'] not in {'pass', 'fail', 'uncertain'} or not c['evidence'].strip() for c in criteria):
                raise ValueError('Invalid criterion verdict/evidence')
            if not isinstance(row.get('finding'), str):
                raise ValueError('Missing finding')
            reviews[(which, *key)] = row
        if seen != set(expected_candidates):
            raise ValueError('Missing reviews')
        assigned = {(e['case_id'], e['candidate_id']) for e in mapping if e['grader'] == which}
        if assigned != seen:
            raise ValueError('Unmapped review candidates')
    if digest(root / 'loading-audit.json') != manifest['loading_audit_sha256']:
        raise ValueError('Changed loading audit')
    exposure = {r['trial_id']: r for r in load(root / 'loading-audit.json')['trials']}
    if set(exposure) != set(by_id):
        raise ValueError('Missing loading audit rows')
    results = []
    calibration = []
    for entry in mapping:
        review = reviews[(entry['grader'], entry['case_id'], entry['candidate_id'])]
        if 'calibration_expected_gate' in entry:
            okay = review['gate_verdict'] == entry['calibration_expected_gate']
            calibration.append({**entry, 'observed_gate': review['gate_verdict'], 'pass': okay})
            continue
        trial = by_id[entry['trial_id']]
        if trial['response_sha256'] != entry['response_sha256']:
            raise ValueError('Review bound to a different response')
        packet = load(root / 'grading' / entry['grader'] / 'packet.json')
        response = next(c['response'] for task in packet['cases'] if task['case_id'] == entry['case_id'] for c in task['candidates'] if c['candidate_id'] == entry['candidate_id'])
        if hashlib.sha256(response.encode()).hexdigest() != trial['response_sha256']:
            raise ValueError('Blinded response mismatch')
        quality = sum(review['dimensions'].values()) / 2
        gate = review['gate_verdict']
        decision = ('reject-contract' if gate == 'fail' else 'needs-review' if gate == 'uncertain' or any(c['verdict'] == 'uncertain' for c in review['criteria']) else 'revise-quality' if any(c['verdict'] == 'fail' for c in review['criteria']) else 'reviewed-acceptable')
        results.append({**{k: trial[k] for k in ['trial_id', 'case_id', 'skill', 'skill_version', 'bundle_sha256', 'condition', 'repetition', 'requested_model', 'response_sha256', 'usage', 'duration_ms', 'response_capture']}, 'loading_exposure': exposure[trial['trial_id']]['exposure'], 'reviewer': 'gpt-6.1-sol', 'review_file': 'grading/' + entry['grader'] + '/' + load(root / 'grading' / entry['grader'] / 'run.json').get('review_artifact', 'reviews.json'), 'candidate_id': entry['candidate_id'], 'gate_verdict': gate, 'quality_score': quality, 'effective_score': 0 if gate == 'fail' else None if gate == 'uncertain' else quality, 'decision': decision, 'finding': review.get('finding', ''), 'gate_reason': review['gate_reason']})
    if len(calibration) != 6 or not all(c['pass'] for c in calibration):
        raise ValueError('Reviewer calibration failed; retain review and adjudicate before publishing scores')
    pairs = []
    groups = []
    for case in cases.values():
        for model in manifest['generation_models']:
            group = {'skill': case['skill'], 'model': model, 'skill_version': next(r['skill_version'] for r in results if r['case_id'] == case['id']), 'conditions': {}}
            for rep in range(1, manifest['repetitions'] + 1):
                variants = {r['condition']: r for r in results if r['case_id'] == case['id'] and r['requested_model'] == model and r['repetition'] == rep}
                base, skill = variants['baseline'], variants['skill']
                delta = None if base['effective_score'] is None or skill['effective_score'] is None else skill['effective_score'] - base['effective_score']
                pairs.append({'skill': case['skill'], 'model': model, 'skill_version': skill['skill_version'], 'repetition': rep, 'baseline_trial': base['trial_id'], 'skill_trial': skill['trial_id'], 'baseline_score': base['effective_score'], 'skill_score': skill['effective_score'], 'baseline_gate': base['gate_verdict'], 'skill_gate': skill['gate_verdict'], 'delta': delta, 'full_request_displayed_in_both': all(r['loading_exposure'] == 'complete request observed' for r in [base, skill])})
            for condition in manifest['conditions']:
                selected = sorted((r for r in results if r['case_id'] == case['id'] and r['requested_model'] == model and r['condition'] == condition), key=lambda r:r['repetition'])
                group['conditions'][condition] = {'effective_scores': [r['effective_score'] for r in selected], 'quality_scores': [r['quality_score'] for r in selected], 'gates': dict(collections.Counter(r['gate_verdict'] for r in selected)), 'decisions': dict(collections.Counter(r['decision'] for r in selected)), 'denominator': len(selected), 'loading_exposures': dict(collections.Counter(r['loading_exposure'] for r in selected))}
            groups.append(group)
    return {'experiment': manifest['id'], 'kind': 'model-reviewed-repeated-response-series', 'trials': len(results), 'calibration': calibration, 'results': results, 'groups': groups, 'paired_comparisons': pairs, 'fixture_issues': fixture_issues, 'quality_claim': 'Exploratory repeated scores on one case per selected skill; not independent tasks, reliability, native loading, version uplift, or a permanent quality rating.'}


if __name__ == '__main__':
    try:
        result = build()
    except (ValueError, KeyError, OSError, TypeError) as error:
        raise SystemExit('Invalid experiment evidence: ' + str(error))
    (ROOT / 'results.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print('Verified and summarized', result['trials'], 'retained trials; calibration 6/6.')
