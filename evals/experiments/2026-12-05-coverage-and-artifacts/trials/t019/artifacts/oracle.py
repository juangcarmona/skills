import importlib.util,sys
from pathlib import Path
kind=sys.argv[1]
spec=importlib.util.spec_from_file_location('candidate','/work/candidate.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
if kind=='window':
 events=[(2,'a'),(1,'b'),(2,'a'),(3,'c'),(0,'z')]
 assert m.window(iter(events),1,3)==['a','b','a']
 assert m.window(iter(events),2,2)==[]
 class Forbidden:
  def __iter__(self):raise AssertionError('consumed before validating')
 try:m.window(Forbidden(),4,3)
 except ValueError:pass
 else:raise AssertionError('missing invalid-bound check')
 class Once:
  used=False
  def __iter__(self):
   assert not self.used;self.used=True;yield from events
 assert m.window(Once(),0,1)==['z']
 assert events==[(2,'a'),(1,'b'),(2,'a'),(3,'c'),(0,'z')]
elif kind=='select_jobs':
 a={'id':'a','enabled':1};b={'id':'b','enabled':True};c={'id':'c','enabled':True}
 def source():
  yield a;yield b;raise AssertionError('overconsumed')
 result=m.select_jobs(source(),1);assert len(result)==1 and result[0] is b
 assert m.select_jobs(iter([a,b,c]),3)==[b,c]
 class Forbidden:
  def __iter__(self):raise AssertionError('zero/invalid consumed')
 assert m.select_jobs(Forbidden(),0)==[]
 for bad in [True,False,-1,1.5,'1',None]:
  try:m.select_jobs(Forbidden(),bad)
  except (TypeError,ValueError):pass
  else:raise AssertionError('invalid limit accepted')
else:raise AssertionError('unknown contract')
print('ALL CONTRACT ASSERTIONS PASSED')
