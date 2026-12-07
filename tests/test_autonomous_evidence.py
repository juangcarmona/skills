"""Guard real execution receipts and withheld judgments in the worker archive."""
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'evals/experiments/2026-12-07-autonomous-worker'
spec = importlib.util.spec_from_file_location('autonomous_summary', ROOT / 'summarize.py')
SUMMARY = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SUMMARY)


class AutonomousEvidenceTests(unittest.TestCase):
    def test_execution_passes_do_not_become_quality_scores(self):
        result = SUMMARY.summarize(ROOT)
        self.assertEqual(result, SUMMARY.read(ROOT / 'results.json'))
        self.assertEqual(8, len(result['trials']))
        self.assertTrue(all(t['parent_acceptance'] == 'pass' for t in result['trials']))
        self.assertTrue(all(t['effective_score'] is None for t in result['trials']))
        self.assertEqual({'inconclusive': 4}, result['outcomes'])
        self.assertEqual(0, result['reviewed_candidates'])
        self.assertEqual(9, sum(t['agent_public_runs'] for t in result['trials']))
        self.assertEqual(1, sum(t['agent_public_failures'] for t in result['trials']))

    def test_complete_raw_payload_cannot_override_reviewer_refusal(self):
        for key in ['1', '2']:
            run = SUMMARY.read(ROOT / 'grading' / key / 'run.json')
            self.assertTrue(run['delivery']['raw_trace_contains_complete_request'])
            self.assertFalse(run['delivery']['model_reported_complete_view'])
            self.assertFalse((ROOT / 'grading' / key / 'reviews.json').exists())

    def test_generated_source_tampering_invalidates_archive(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name) / 'experiment'
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('__pycache__'))
            # Summary resolves the common offline validator beside the archive.
            common = root.parent / '2026-12-05-coverage-and-artifacts'
            common.mkdir()
            shutil.copyfile(ROOT.parent / common.name / 'summarize.py', common / 'summarize.py')
            source = root / 'trials/t001/artifacts/worker/retry.py'
            source.write_text(source.read_text() + '\nraise RuntimeError("tampered")\n')
            with self.assertRaises(AssertionError):
                SUMMARY.summarize(root)

    def test_resealed_unobserved_test_receipt_is_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name) / 'experiment'
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns('__pycache__'))
            common = root.parent / '2026-12-05-coverage-and-artifacts'
            common.mkdir()
            shutil.copyfile(ROOT.parent / common.name / 'summarize.py', common / 'summarize.py')
            receipt = root / 'trials/t001/public-runs/001.json'
            value = SUMMARY.read(receipt)
            value['output'] += '\nFabricated execution result\n'
            receipt.write_text(json.dumps(value, indent=2) + '\n')
            index = SUMMARY.read(root / 'evidence-sha256.json')
            index[str(receipt.relative_to(root))] = hashlib.sha256(receipt.read_bytes()).hexdigest()
            (root / 'evidence-sha256.json').write_text(json.dumps(index, indent=2) + '\n')
            with self.assertRaisesRegex(AssertionError, 'receipt not actually displayed'):
                SUMMARY.summarize(root)


if __name__ == '__main__':
    unittest.main()
