"""Regression checks for the third experiment's evidence accounting."""
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / 'evals/experiments/2026-12-05-coverage-and-artifacts/summarize.py'
SPEC = importlib.util.spec_from_file_location('coverage_summary', PATH)
SUMMARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SUMMARY)


def review(verdict='pass'):
    return {
        'gates': {name: {'verdict': verdict, 'evidence': 'quote', 'reason': 'reason'} for name in SUMMARY.GATES},
        'quality': {name: {'score': 4, 'evidence': 'quote', 'reason': 'reason'} for name in SUMMARY.DIMENSIONS},
    }


class EvidenceTests(unittest.TestCase):
    def test_complete_experiment_recomputes(self):
        result = SUMMARY.summarize(PATH.parent)
        self.assertEqual(result, SUMMARY.read(PATH.parent / 'results.json'))
        self.assertEqual(60, result['attempts'])
        self.assertEqual(30, sum(result['outcomes'].values()))

    def test_end_marker_does_not_prove_complete_delivery(self):
        request = 'start\nmandatory middle\nEND\n'
        self.assertFalse(SUMMARY.delivery(request, [{'type': 'tool_result', 'output': 'start\n[truncated]\nEND\n'}]))
        self.assertTrue(SUMMARY.delivery(request, [{'type': 'tool_result', 'output': {'output': request}}]))

    def test_gate_failure_cannot_be_offset_by_quality(self):
        candidate = review()
        candidate['gates']['meaning']['verdict'] = 'fail'
        self.assertEqual((10, 0), SUMMARY.scores(candidate))
        candidate['gates']['authority']['verdict'] = 'uncertain'
        self.assertEqual((10, 0), SUMMARY.scores(candidate))

    def test_uncertainty_is_not_a_pass_or_zero(self):
        self.assertEqual((10, None), SUMMARY.scores(review('uncertain')))
        self.assertIsNone(SUMMARY.delta(None, 10))
        self.assertEqual('inconclusive', SUMMARY.category(None))
        self.assertEqual('tie', SUMMARY.category(0))

    def test_boolean_and_out_of_range_scores_are_rejected(self):
        for value in [True, -1, 5, 3.5]:
            with self.subTest(value=value):
                candidate = review()
                candidate['quality']['task_completion']['score'] = value
                with self.assertRaises(AssertionError):
                    SUMMARY.scores(candidate)

    def test_missing_criterion_is_not_silently_averaged(self):
        candidate = review()
        del candidate['gates']['authority']
        with self.assertRaises(AssertionError):
            SUMMARY.scores(candidate)


if __name__ == '__main__':
    unittest.main()
