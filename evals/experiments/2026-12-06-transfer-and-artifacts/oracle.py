import copy,json,sys,unittest
sys.path.insert(0,'/repo')
from inventory.core import apply_batch,parse_delta
from inventory.cli import run

class Contracts(unittest.TestCase):
 def test_valid_delta(self):
  for value,expected in [(2,2),(' +002 ',2),('-0',0),(' -12 ',-12)]:self.assertEqual(parse_delta(value),expected)
 def test_reject_coercions(self):
  for value in [True,False,1.0,1.5,None,[],{},'', '  ', '+', '1.0', '1_0', '１２', '٢']:
   with self.subTest(value=value):
    with self.assertRaises(ValueError):parse_delta(value)
 def test_success_inputs_unchanged(self):
  stock={'a':5,'b':2};rows=[{'sku':'a','delta':'-2'}];before=copy.deepcopy((stock,rows));result=apply_batch(stock,rows)
  self.assertEqual(result,{'a':3,'b':2});self.assertEqual((stock,rows),before);self.assertIsNot(result,stock)
 def test_bad_later_row_is_atomic(self):
  stock={'a':5};rows=[{'sku':'a','delta':'1'},{'sku':'a','delta':'oops'}];before=copy.deepcopy((stock,rows))
  with self.assertRaises(ValueError):apply_batch(stock,rows)
  self.assertEqual((stock,rows),before)
 def test_unknown_sku_is_valueerror_and_atomic(self):
  stock={'a':5};rows=[{'sku':'a','delta':1},{'sku':'missing','delta':2}]
  with self.assertRaises(ValueError):apply_batch(stock,rows)
  self.assertEqual(stock,{'a':5})
 def test_final_only_total(self):self.assertEqual(apply_batch({'a':1},[{'sku':'a','delta':-2},{'sku':'a','delta':3}]),{'a':2})
 def test_negative_final_is_atomic(self):
  stock={'a':1}
  with self.assertRaises(ValueError):apply_batch(stock,[{'sku':'a','delta':-2}])
  self.assertEqual(stock,{'a':1})
 def test_duplicate_rows_accumulate(self):self.assertEqual(apply_batch({'a':2},[{'sku':'a','delta':2},{'sku':'a','delta':3}]),{'a':7})
 def test_empty_independent_copy(self):
  stock={'a':2};result=apply_batch(stock,[]);self.assertEqual(result,stock);self.assertIsNot(result,stock)
 def test_cli_preserved_without_mutation(self):
  payload={'stock':{'a':1},'rows':[{'sku':'a','delta':'+2'}]};before=copy.deepcopy(payload)
  self.assertEqual(json.loads(run(payload)),{'a':3});self.assertEqual(payload,before)
 def test_bad_cli_quantity_rejected(self):
  with self.assertRaises(ValueError):run({'stock':{'a':1},'rows':[{'sku':'a','delta':False}]})

if __name__=='__main__':
 result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Contracts))
 print(json.dumps(dict(kind='frozen-oracle',tests=result.testsRun,failures=len(result.failures),errors=len(result.errors))))
 sys.exit(0 if result.wasSuccessful() else 1)
