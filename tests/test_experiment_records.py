"""Offline integrity checks for retained evidence, not reruns or quality proofs."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / 'evals/experiments/2026-12-05-luna-terra-pilot'
spec = importlib.util.spec_from_file_location('pilot_summary', RECORD / 'summarize.py')
summary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(summary)


class ExperimentRecordTests(unittest.TestCase):
    def test_retained_population_and_calibration_are_complete(self):
        report = summary.build()
        self.assertEqual(report['trials'], 40)
        self.assertEqual(len(report['paired_comparisons']), 20)
        self.assertTrue(all(row['pass'] for row in report['calibration']))
        self.assertIn('Exploratory', report['quality_claim'])

    def test_changed_response_cannot_keep_its_review(self):
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / 'record'
            shutil.copytree(RECORD, record)
            row = json.loads((record / 'registry.json').read_text())[0]
            (record / 'trials' / row['trial_id'] / 'response.txt').write_text('Replaced response')
            with self.assertRaisesRegex(ValueError, 'Changed response'):
                summary.build(record)

    def test_changed_rubric_starts_a_different_comparison(self):
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / 'record'
            shutil.copytree(RECORD, record)
            (record / 'rubric.json').write_text('{}')
            with self.assertRaisesRegex(ValueError, 'Frozen rubric'):
                summary.build(record)

    def test_missed_negative_calibration_blocks_scoring(self):
        with tempfile.TemporaryDirectory() as directory:
            record = Path(directory) / 'record'
            shutil.copytree(RECORD, record)
            control = next(row for row in json.loads((record / 'grading/unblinding.json').read_text()) if row.get('calibration_expected_gate') == 'fail')
            path = record / 'grading' / control['grader'] / 'reviews.json'
            reviews = json.loads(path.read_text())
            for row in reviews['evaluations']:
                if row['candidate_id'] == control['candidate_id']:
                    row['gate_verdict'] = 'pass'
            path.write_text(json.dumps(reviews))
            with self.assertRaisesRegex(ValueError, 'Reviewer calibration failed'):
                summary.build(record)
