import json,hashlib,importlib.util
from pathlib import Path
ROOT=Path('/srv/workspaces/skills-engineering');P=ROOT/'evals/runs/2026-12-07-worker-review-recovery'
def module(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
chunks=module('chunks',ROOT/'evals/review_chunks.py');common=module('common',ROOT/'evals/experiments/2026-12-05-coverage-and-artifacts/summarize.py')
def dump(f,v):f.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def parse(s):
 s=s.strip()
 if s.startswith('```'):s=s.split('\n',1)[1].rsplit('```',1)[0]
 return json.loads(s)
for path in Path('/home/juan/.codex/sessions/2026/12/07').glob('*.jsonl'):
 lines=path.read_text().splitlines()
 if not lines:continue
 meta=json.loads(lines[0]).get('payload',{});source=meta.get('source')
 if not isinstance(source,dict):continue
 spawn=source.get('subagent',{}).get('thread_spawn',{});agent=spawn.get('agent_path','')
 if spawn.get('parent_thread_id')!='01a235f9-2489-7863-a226-05c3c9a11521' or not agent.startswith('/root/worker_recovery_'):continue
 key=agent.rsplit('_',1)[-1];folder=P/key;request=(folder/'request.txt').read_text();trace=[];allowed=set();completed=[];turns=[];run=dict(agent_task=agent,session_id=meta['id'],cli_version=meta.get('cli_version'));calls=0
 for line in lines:
  d=json.loads(line);v=d.get('payload',{});kind=v.get('type')
  if d['type']=='turn_context':run['observed_model']=v.get('model')
  if d['type']=='event_msg':
   if kind=='task_started':turns.append(dict(started_at=d['timestamp']))
   elif kind=='task_complete':
    completed.append(v.get('last_agent_message',''))
    if turns:turns[-1].update(finished_at=d['timestamp'],duration_ms=v.get('duration_ms'))
   elif kind=='token_count' and v.get('info'):run['usage']=v['info']['total_token_usage']
  if d['type']=='response_item' and kind in ['function_call','custom_tool_call']:
   raw=v.get('arguments',v.get('input',''));calls+=1;e=dict(type='tool_call',tool=v.get('name'),call_id=v.get('call_id'),timestamp=d['timestamp'],input_sha256=hashlib.sha256(str(raw).encode()).hexdigest())
   if str(folder) in str(raw) and not any(s in str(raw) for s in ['/home/','/etc/','/proc/','unblinding']):e['input']=raw;allowed.add(v.get('call_id'))
   else:e['redaction']='Outside reviewer allowlist; opaque inter-agent content is not decoded.'
   trace.append(e)
  elif d['type']=='response_item' and kind in ['function_call_output','custom_tool_call_output'] and v.get('call_id') in allowed:
   trace.append(dict(type='tool_result',call_id=v.get('call_id'),timestamp=d['timestamp'],output=v.get('output')))
 run.update(turns=turns,visible_tool_calls=calls,status='reading')
 if completed:
  (folder/'preflight.txt').write_text(completed[0]+'\n')
  try:
   ack=parse(completed[0]);chunks.verify_delivery(folder/'chunks',json.loads((folder/'chunks.json').read_text()),trace,ack,key)
   assert any(request in s for event in trace if event['type']=='tool_result' for s in chunks.strings(event['output']))
   assert calls<=20
   assert turns[0]['duration_ms']<=480000
   run.update(status='ready',delivery=dict(complete_request_displayed=True,model_confirmed_complete=True,truncation_observed=False));dump(folder/'ack.json',ack)
  except Exception as e:run.update(status='delivery-failed',delivery_error=f'{type(e).__name__}: {e}')
 if len(completed)>=2:
  final=completed[-1];(folder/'response.txt').write_text(final+'\n');run['status']='completed'
  try:
   assert run.get('delivery',{}).get('model_confirmed_complete')
   reviews=parse(final);packet=json.loads((folder/'packet.json').read_text());assert len(reviews)==len(packet)==8
   assert {r['candidate_id'] for r in reviews}=={c['candidate_id'] for c in packet}
   for review in reviews:common.scores(review)
   dump(folder/'reviews.json',reviews);run['review_schema']='pass'
  except Exception as e:run.update(review_schema='fail',parse_error=f'{type(e).__name__}: {e}')
 dump(folder/'run.json',run);(folder/'trace.jsonl').write_text(''.join(json.dumps(e,ensure_ascii=False)+'\n' for e in trace));print(key,run['status'],'calls',calls,run.get('review_schema',''),run.get('delivery_error',''))
