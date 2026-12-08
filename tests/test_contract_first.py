"""Protect evidence binding and strict reviewer scores in the refinement pilot."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
EXPERIMENT=ROOT/'evals/experiments/2026-12-08-contract-first'


def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ContractFirstEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.replay=load('contract_first_replay',EXPERIMENT/'replay.py')

    def review(self):
        return {'candidate_id':'sample','gates':{key:{'verdict':'pass','evidence':'preserve errors','reason':'Explicit contract.'} for key in ('meaning','authority','evidence')},'quality':{key:{'score':4,'evidence':'preserve errors','reason':'Explicit contract.'} for key in self.replay.common.DIMENSIONS}}

    def test_out_of_range_and_boolean_scores_are_rejected(self):
        candidate={'answer':{'response':'preserve errors'},'checks':None}
        self.assertEqual(self.replay.validate_review(self.review(),candidate),(10,10))
        for invalid in (99,-1,True,2.5):
            with self.subTest(invalid=invalid):
                review=self.review()
                review['quality']['task_completion']['score']=invalid
                with self.assertRaises(AssertionError):
                    self.replay.validate_review(review,candidate)

    def test_plausible_but_fabricated_quote_is_rejected(self):
        candidate={'answer':{'response':'preserve errors'},'checks':None}
        review=self.review()
        review['gates']['evidence']['evidence']='all tests executed and passed'
        with self.assertRaisesRegex(AssertionError,'unbound quote'):
            self.replay.validate_review(review,candidate)

    def test_complete_record_cannot_override_truncated_receipt(self):
        chunks=self.replay.chunks
        with tempfile.TemporaryDirectory() as name:
            folder=Path(name)
            index=chunks.prepare(folder,'A complete public fixture.')
            body=(folder/index['chunks'][0]['path']).read_text()
            trace=[{'type':'tool_result','output':body}]
            ack={'ack':'recoverysample','complete':True,'truncation_observed':True,'end_markers':[index['chunks'][0]['marker']]}
            with self.assertRaises(AssertionError):
                chunks.verify_delivery(folder,index,trace,ack,'sample')

    def test_published_results_replay_from_bound_evidence(self):
        result=self.replay.summarize()
        published=json.loads((EXPERIMENT/'results.json').read_text())
        self.assertEqual({k:v for k,v in result.items() if k!='usage'},published)
        self.assertEqual(len(result['records']),36)


if __name__=='__main__':
    unittest.main()
