"""Protect mixed comparison populations, native delivery and generated artifacts."""
import importlib.util,json,shutil,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'evals/experiments/2026-12-06-transfer-and-artifacts'
def module(name,path):
 spec=importlib.util.spec_from_file_location(name,path);value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value);return value
SUMMARY=module('transfer_summary',ROOT/'summarize.py')
ARTIFACTS=module('transfer_artifacts',ROOT/'artifacts.py')

class TransferEvidenceTests(unittest.TestCase):
 def test_recomputes_separate_populations(self):
  result=SUMMARY.summarize(ROOT)
  self.assertEqual(result,SUMMARY.read(ROOT/'results.json'))
  self.assertEqual(22,result['attempts']);self.assertEqual(11,result['paired_comparisons'])
  self.assertEqual(7,result['comparisons']['old-vs-new']['pairs'])
  self.assertEqual(4,result['comparisons']['baseline-vs-skill']['pairs'])
  repeat=[p for p in result['pairs'] if p['case_id']=='guardrails-node-repeat']
  self.assertEqual([1,2,3],[p['repetition'] for p in repeat]);self.assertEqual(4,len(result['artifacts']))
 def test_generated_artifact_tampering_invalidates_evidence(self):
  with tempfile.TemporaryDirectory() as name:
   root=Path(name)/'experiment';shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns('__pycache__'))
   source=root/'trials/t001/artifacts/inventory/core.py';source.write_text(source.read_text()+'\nraise RuntimeError("changed")\n')
   with self.assertRaises(AssertionError):SUMMARY.summarize(root)
 def test_materializer_rejects_path_escape_before_execution(self):
  with tempfile.TemporaryDirectory() as name:
   root=Path(name);folder=root/'trials/bad';folder.mkdir(parents=True)
   (folder/'response.txt').write_text(json.dumps(dict(files={'../escape.py':'raise AssertionError()'},rationale='test',verification='not run')))
   result=ARTIFACTS.materialize('bad',root)
   self.assertEqual('invalid-artifact',result['status']);self.assertFalse((root/'escape.py').exists())
 def test_native_capture_is_explicit_delivery_without_inference(self):
  result=SUMMARY.summarize(ROOT)['native']
  self.assertEqual(0,result['model_inferences']);self.assertEqual(4,result['selected_body_delivered']);self.assertTrue(result['actual_entry_body_delivered'])
  for scenario in ['collision-project','collision-personal']:
   capture=SUMMARY.read(ROOT/'native-loading'/f'{scenario}.json')
   start=next(e['message'] for e in capture['events'] if e['direction']=='request' and e['message'].get('method')=='turn/start')
   selected=next(i for i in start['params']['input'] if i['type']=='skill')
   self.assertEqual(capture['selected_path'],selected['path'])

if __name__=='__main__':unittest.main()
