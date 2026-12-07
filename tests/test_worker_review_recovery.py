"""Keep recovered scores tied to unchanged artifacts and actual review evidence."""
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1] / 'evals/experiments/2026-12-07-worker-review-recovery'
spec = importlib.util.spec_from_file_location('worker_recovery_summary', ROOT / 'summarize.py')
SUMMARY = importlib.util.module_from_spec(spec)
spec.loader.exec_module(SUMMARY)


class WorkerRecoveryTests(unittest.TestCase):
    def test_recomputes_scores_without_replacing_failed_attempt(self):
        value = SUMMARY.summarize(ROOT)
        self.assertEqual(value, SUMMARY.read(ROOT / 'results.json'))
        self.assertEqual(0, value['new_generations'])
        self.assertEqual(16, value['review_records'])
        self.assertTrue(all(c['correct'] for c in value['calibration']))
        self.assertTrue(all(not r['gate_disagreements'] for r in value['agreement']))
        old = SUMMARY.read(ROOT.parent / '2026-12-07-autonomous-worker/results.json')
        self.assertEqual(0, old['reviewed_candidates'])
        self.assertTrue(all(t['effective_score'] is None for t in old['trials']))

    def test_resealed_fabricated_quote_is_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            base = Path(name)
            for relative in [ROOT.name, '2026-12-07-autonomous-worker', '2026-12-05-coverage-and-artifacts']:
                shutil.copytree(ROOT.parent / relative, base / relative, ignore=shutil.ignore_patterns('__pycache__'))
            root = base / ROOT.name
            reviews = SUMMARY.read(root / '1/reviews.json')
            reviews[0]['quality']['task_completion']['evidence'] = 'fabricated quote absent from every candidate'
            data = json.dumps(reviews, indent=2) + '\n'
            (root / '1/reviews.json').write_text(data)
            (root / '1/response.txt').write_text(data)
            index = SUMMARY.read(root / 'evidence-sha256.json')
            for relative in ['1/reviews.json', '1/response.txt']:
                index[relative] = hashlib.sha256((root / relative).read_bytes()).hexdigest()
            (root / 'evidence-sha256.json').write_text(json.dumps(index, indent=2) + '\n')
            with self.assertRaisesRegex(AssertionError, 'quote absent'):
                SUMMARY.summarize(root)


if __name__ == '__main__':
    unittest.main()
