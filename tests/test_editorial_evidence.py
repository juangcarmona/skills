"""Keep editorial scores grounded in the frozen responses and exact quotations."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
EXPERIMENT=ROOT/'evals/experiments/2026-12-09-editorial-clarity'


class EditorialEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec=importlib.util.spec_from_file_location('editorial_replay',EXPERIMENT/'replay.py')
        cls.replay=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.replay)

    def review(self):
        return {'candidate_id':'sample','gates':{key:{'verdict':'pass','evidence':'The actor is unknown.','reason':'Preserves the supplied uncertainty.'} for key in ('meaning','authority','evidence')},'quality':{key:{'score':4,'evidence':'The actor is unknown.','reason':'Clear and faithful.'} for key in self.replay.common.DIMENSIONS}}

    def test_quality_requires_integer_scores_in_range(self):
        candidate={'revision':'The actor is unknown.','note':''}
        self.assertEqual(self.replay.validate_review(self.review(),candidate),(10,10))
        for invalid in (99,-1,True,2.5):
            with self.subTest(invalid=invalid):
                review=self.review()
                review['quality']['task_completion']['score']=invalid
                with self.assertRaises(AssertionError):
                    self.replay.validate_review(review,candidate)

    def test_a_source_quote_cannot_substitute_for_candidate_evidence(self):
        review=self.review()
        review['gates']['meaning']['evidence']='Ana sent the notes.'
        with self.assertRaisesRegex(AssertionError,'unbound quote'):
            self.replay.validate_review(review,{'revision':'The actor is unknown.','note':''})

    def test_published_results_replay_from_bound_evidence(self):
        result=self.replay.summarize()
        published=json.loads((EXPERIMENT/'results.json').read_text())
        self.assertEqual({k:v for k,v in result.items() if k!='usage'},published)
        self.assertEqual(len(result['records']),32)


if __name__=='__main__':
    unittest.main()
