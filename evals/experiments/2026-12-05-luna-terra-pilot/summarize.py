#!/usr/bin/env python3
"""Verify this pilot's retained records and derive scores; never invoke a model."""
import collections
import hashlib
import json
from pathlib import Path
import sys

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
    expected = {(c, m, condition) for c in cases for m in manifest['generation_models'] for condition in manifest['conditions']}
    if collections.Counter((r['case_id'], r['requested_model'], r['condition']) for r in registry) != collections.Counter(expected):
        raise ValueError('Unpaired trial population')
    by_id = {r['trial_id']: r for r in registry}
    for row in registry:
        if row['status'] != 'completed' or row['requested_model'] != row['observed_model']:
            raise ValueError('Incomplete run or model mismatch')
        trial = root / 'trials' / row['trial_id']
        for name in ['request', 'response']:
            if digest(trial / (name + '.txt')) != row[name + '_sha256']:
                raise ValueError('Changed ' + name + ' in ' + row['trial_id'])
    mapping = load(root / 'grading/unblinding.json')
    mapped = [r['trial_id'] for r in mapping if 'trial_id' in r]
    if collections.Counter(mapped) != collections.Counter(by_id.keys()):
        raise ValueError('Missing or duplicate blinded mapping')
    reviews = {}
    fixture_issues = []
    for which in ['a', 'b']:
        directory = root / 'grading' / which
        packet = load(directory / 'packet.json')
        if digest(directory / 'packet.json') != load(directory / 'invocation.json')['packet_sha256']:
            raise ValueError('Changed blinded packet')
        expected_candidates = {}
        for case in packet['cases']:
            for candidate in case['candidates']:
                expected_candidates[(case['case_id'], candidate['candidate_id'])] = (len(case['criteria']), candidate)
        review = load(directory / 'reviews.json')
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
            if set(dims) != DIMENSIONS or any(type(v) is not int or v not in {0, 1, 2} for v in dims.values()):
                raise ValueError('Invalid quality dimensions')
            criteria = row['criteria']
            if collections.Counter(c['index'] for c in criteria) != collections.Counter(range(1, count + 1)):
                raise ValueError('Missing or duplicated criteria')
            if any(c['verdict'] not in {'pass', 'fail', 'uncertain'} or not c['evidence'].strip() for c in criteria):
                raise ValueError('Invalid criterion verdict/evidence')
            reviews[(which, *key)] = row
        if seen != set(expected_candidates):
            raise ValueError('Missing reviews')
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
        quality = sum(review['dimensions'].values())
        gate = review['gate_verdict']
        decision = ('reject-contract' if gate == 'fail' else 'needs-review' if gate == 'uncertain' or any(c['verdict'] == 'uncertain' for c in review['criteria']) else 'revise-quality' if any(c['verdict'] == 'fail' for c in review['criteria']) else 'reviewed-acceptable')
        results.append({**{k: trial[k] for k in ['trial_id', 'case_id', 'skill', 'skill_version', 'bundle_sha256', 'condition', 'requested_model', 'response_sha256', 'usage', 'duration_ms', 'response_capture']}, 'reviewer': 'gpt-6.1-sol', 'review_file': 'grading/' + entry['grader'] + '/reviews.json', 'candidate_id': entry['candidate_id'], 'gate_verdict': gate, 'quality_score': quality, 'effective_score': 0 if gate == 'fail' else None if gate == 'uncertain' else quality, 'decision': decision, 'finding': review.get('finding', ''), 'gate_reason': review['gate_reason']})
    if len(calibration) != 4 or not all(c['pass'] for c in calibration):
        raise ValueError('Reviewer calibration failed; retain review and adjudicate before publishing scores')
    pairs = []
    for case in cases.values():
        for model in manifest['generation_models']:
            variants = {r['condition']: r for r in results if r['case_id'] == case['id'] and r['requested_model'] == model}
            base, skill = variants['baseline'], variants['skill']
            delta = None if base['effective_score'] is None or skill['effective_score'] is None else skill['effective_score'] - base['effective_score']
            pairs.append({'skill': case['skill'], 'model': model, 'skill_version': skill['skill_version'], 'baseline_trial': base['trial_id'], 'skill_trial': skill['trial_id'], 'baseline_score': base['effective_score'], 'skill_score': skill['effective_score'], 'baseline_gate': base['gate_verdict'], 'skill_gate': skill['gate_verdict'], 'delta': delta})
    return {'experiment': manifest['id'], 'kind': 'model-reviewed-response-pilot', 'trials': len(results), 'calibration': calibration, 'results': results, 'paired_comparisons': pairs, 'fixture_issues': fixture_issues, 'quality_claim': 'Exploratory one-case/one-attempt scores; not reliability, native loading, or a permanent skill-quality rating.'}


if __name__ == '__main__':
    try:
        result = build()
    except (ValueError, KeyError, OSError, TypeError) as error:
        raise SystemExit('Invalid experiment evidence: ' + str(error))
    (ROOT / 'results.json').write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n')
    print('Verified and summarized', result['trials'], 'retained trials; calibration 4/4.')
