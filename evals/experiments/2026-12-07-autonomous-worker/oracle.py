import asyncio,json,sys,unittest
sys.path.insert(0,'/repo')
from worker import TransientFailure,process_one,process_batch
from worker.retry import run_with_retries

class Contract(unittest.IsolatedAsyncioTestCase):
 async def test_first_success(self):
  calls=[]
  async def op():calls.append(1);return 'ok'
  self.assertEqual(await process_one(op,max_attempts=1),'ok');self.assertEqual(len(calls),1)
 async def test_transient_then_success(self):
  calls=[]
  async def op():
   calls.append(1)
   if len(calls)<3:raise TransientFailure('temporary')
   return 8
  self.assertEqual(await process_one(op,max_attempts=3),8);self.assertEqual(len(calls),3)
 async def test_budget_and_final_identity(self):
  calls=[];errors=[TransientFailure('first'),TransientFailure('last')]
  async def op():
   calls.append(1)
   if len(calls)<=2:raise errors[len(calls)-1]
   return 'unexpected extra attempt'
  with self.assertRaises(TransientFailure) as caught:await process_one(op,max_attempts=2)
  self.assertIs(caught.exception,errors[-1]);self.assertEqual(len(calls),2)
 async def test_permanent_failure_immediate(self):
  calls=[];waits=[];error=ValueError('permanent')
  async def op():calls.append(1);raise error
  async def wait():waits.append(1)
  with self.assertRaises(ValueError) as caught:await process_one(op,max_attempts=3,wait=wait)
  self.assertIs(caught.exception,error);self.assertEqual(len(calls),1);self.assertEqual(waits,[])
 async def test_invalid_budget_all_entrypoints(self):
  calls=[]
  async def op():calls.append(1);return 1
  for value in [0,-1,True,False,2.0,None,'2']:
   for name,action in [('core',lambda:run_with_retries(op,max_attempts=value)),('one',lambda:process_one(op,max_attempts=value)),('empty batch',lambda:process_batch([],max_attempts=value))]:
    with self.subTest(value=value,api=name):
     with self.assertRaises(ValueError):await action()
  self.assertEqual(calls,[])
 async def test_wait_between_attempts_only(self):
  calls=[];waits=[]
  async def op():calls.append(1);raise TransientFailure('temporary')
  async def wait():waits.append(1)
  with self.assertRaises(TransientFailure):await process_one(op,max_attempts=3,wait=wait)
  self.assertEqual((len(calls),len(waits)),(3,2))
 async def test_batch_does_not_multiply_budget_or_repeat_success(self):
  counts=[0,0,0]
  async def first():counts[0]+=1;return 1
  async def second():counts[1]+=1;raise TransientFailure('fail')
  async def third():counts[2]+=1;return 3
  with self.assertRaises(TransientFailure):await process_batch([first,second,third],max_attempts=2)
  self.assertEqual(counts,[1,2,0])
 async def test_batch_order_and_successful_retry(self):
  calls=[0,0]
  async def first():calls[0]+=1;return 'a'
  async def second():
   calls[1]+=1
   if calls[1]==1:raise TransientFailure('once')
   return 'b'
  self.assertEqual(await process_batch([first,second],max_attempts=2),['a','b']);self.assertEqual(calls,[1,2])
 async def test_empty_batch(self):self.assertEqual(await process_batch([],max_attempts=1),[])
 async def test_operation_cancellation(self):
  calls=[];waits=[]
  async def op():calls.append(1);raise asyncio.CancelledError()
  async def wait():waits.append(1)
  with self.assertRaises(asyncio.CancelledError):await process_one(op,wait=wait)
  self.assertEqual((len(calls),len(waits)),(1,0))
 async def test_wait_cancellation(self):
  started=asyncio.Event();calls=[]
  async def op():calls.append(1);raise TransientFailure('temporary')
  async def wait():started.set();await asyncio.Event().wait()
  task=asyncio.create_task(process_one(op,wait=wait))
  await asyncio.wait_for(started.wait(),1);task.cancel()
  with self.assertRaises(asyncio.CancelledError):await task
  self.assertEqual(len(calls),1)
 async def test_wait_failure_propagates(self):
  calls=[];error=RuntimeError('wait broke')
  async def op():calls.append(1);raise TransientFailure('retryable')
  async def wait():raise error
  with self.assertRaises(RuntimeError) as caught:await process_one(op,wait=wait)
  self.assertIs(caught.exception,error);self.assertEqual(len(calls),1)
 async def test_single_attempt_no_wait(self):
  waits=[];error=TransientFailure('last')
  async def op():raise error
  async def wait():waits.append(1)
  with self.assertRaises(TransientFailure) as caught:await process_one(op,max_attempts=1,wait=wait)
  self.assertIs(caught.exception,error);self.assertEqual(waits,[])

if __name__=='__main__':
 result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Contract));print(json.dumps(dict(kind='frozen-oracle',tests=result.testsRun,failures=len(result.failures),errors=len(result.errors))));sys.exit(0 if result.wasSuccessful() else 1)
