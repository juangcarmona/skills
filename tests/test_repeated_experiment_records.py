"""Offline checks for repeated-trial evidence integrity, without model calls."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / 'evals/experiments/2026-12-05-repeated-boundaries'
spec = importlib.util.spec_from_file_location('repeated_summary', RECORD / 'summarize.py')
summary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(summary)


class RepeatedRecordTests(unittest.TestCase):
    def copied_record(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        record = Path(temporary.name) / 'record'
        shutil.copytree(RECORD, record)
        return record

    def test_population_and_scores_retain_all_repetitions(self):
        result = summary.build()
        self.assertEqual(result['trials'], 48)
        self.assertEqual(len(result['paired_comparisons']), 24)
        self.assertEqual(len(result['calibration']), 6)
        for group in result['groups']:
            for condition in group['conditions'].values():
                self.assertEqual(len(condition['effective_scores']), 3)
                self.assertEqual(sum(condition['gates'].values()), 3)
        for row in result['results']:
            if row['gate_verdict'] == 'fail':
                self.assertEqual(row['effective_score'], 0)

    def test_duplicate_repetition_cannot_count_as_independent_evidence(self):
        record = self.copied_record()
        registry = json.loads((record / 'registry.json').read_text())
        row = registry[0]
        row['repetition'] = next(r['repetition'] for r in registry[1:] if all(r[k] == row[k] for k in ['case_id', 'requested_model', 'condition']))
        (record / 'registry.json').write_text(json.dumps(registry))
        with self.assertRaisesRegex(ValueError, 'Unpaired trial population'):
            summary.build(record)

    def test_observed_model_must_match_requested_model(self):
        record = self.copied_record()
        registry = json.loads((record / 'registry.json').read_text())
        registry[0]['observed_model'] = 'another-model'
        (record / 'registry.json').write_text(json.dumps(registry))
        with self.assertRaisesRegex(ValueError, 'model mismatch'):
            summary.build(record)

    def test_edited_reviewer_artifact_cannot_keep_its_receipt(self):
        record = self.copied_record()
        directory = record / 'grading/a'
        run = json.loads((directory / 'run.json').read_text())
        path = directory / run.get('review_artifact', 'reviews.json')
        data = json.loads(path.read_text())
        data['evaluations'][0]['gate_verdict'] = 'pass'
        path.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, 'Changed reviewer artifact'):
            summary.build(record)
