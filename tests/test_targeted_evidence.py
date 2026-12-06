"""Protect matched-version evidence and retained raw answers."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

DATA = Path(__file__).resolve().parents[1] / 'evals/experiments/2026-12-06-targeted-refinements'
SPEC = importlib.util.spec_from_file_location('matched_evidence', DATA / 'summarize.py')
SUMMARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SUMMARY)


class MatchedEvidenceTests(unittest.TestCase):
    def test_retained_results_and_matched_populations(self):
        result = SUMMARY.summarize(DATA)
        self.assertEqual(result, SUMMARY.read(DATA / 'results.json'))
        self.assertEqual(24, result['attempts'])
        self.assertEqual(12, sum(result['outcomes'].values()))
        for population in ['published-regression', 'fresh-author-designed']:
            self.assertEqual(6, sum(result['populations'][population].values()))
        by_trial = {r['trial_id']: r for r in result['trials']}
        for pair in result['pairs']:
            old, new = by_trial[pair['old_trial']], by_trial[pair['new_trial']]
            self.assertEqual((old['model'], old['case_id']), (new['model'], new['case_id']))
            self.assertEqual(('0.1.0', '0.1.1'), (old['version'], new['version']))

    def test_changed_answer_cannot_keep_its_judgment(self):
        with tempfile.TemporaryDirectory() as name:
            copy = Path(name) / 'experiment'
            shutil.copytree(DATA, copy, ignore=shutil.ignore_patterns('__pycache__'))
            response = copy / 'trials/t001/response.txt'
            response.write_text(response.read_text() + '\nUnsupported new statement.\n')
            with self.assertRaises(AssertionError):
                SUMMARY.summarize(copy)

    def test_swapping_version_labels_invalidates_the_record(self):
        with tempfile.TemporaryDirectory() as name:
            copy = Path(name) / 'experiment'
            shutil.copytree(DATA, copy, ignore=shutil.ignore_patterns('__pycache__'))
            path = copy / 'registry.json'
            rows = json.loads(path.read_text())
            rows[0]['condition'] = 'new' if rows[0]['condition'] == 'old' else 'old'
            path.write_text(json.dumps(rows))
            with self.assertRaises(AssertionError):
                SUMMARY.summarize(copy)


if __name__ == '__main__':
    unittest.main()
