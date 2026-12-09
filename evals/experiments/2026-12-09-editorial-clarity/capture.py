"""Capture public fixture reads and final responses from the declared local sessions."""
import hashlib, importlib.util, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('chunks',ROOT/'chunks.py');chunks=importlib.util.module_from_spec(spec);spec.loader.exec_module(chunks)
def dump(p,v):p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def parse(s):
 s=s.strip()
 if s.startswith('```'):s=s.split('\n',1)[1].rsplit('```',1)[0]
 return json.loads(s)
def capture():
 for day in ('07','08','09'):
  for p in (Path('/home/juan/.codex/sessions/2026/12')/day).glob('*.jsonl'):
   with p.open() as f:
    first=f.readline()
    if not first:continue
    meta=json.loads(first).get('payload',{});source=meta.get('source')
    if not isinstance(source,dict):continue
    spawn=source.get('subagent',{}).get('thread_spawn',{});agent=spawn.get('agent_path','')
    if spawn.get('parent_thread_id')!='01a235f9-2489-7863-a226-05c3c9a11521' or not agent.startswith('/root/editorial_'):continue
    suffix=agent.removeprefix('/root/editorial_')
    folder=ROOT/('grading' if suffix.startswith('judge_') else 'generation')/suffix.replace('_','-')
    if not folder.is_dir():continue
    rows=[json.loads(line) for line in f]
   trace=[];allowed=set();completed=[];turns=[];calls=0
   run={'agent_task':agent,'session_id':meta['id'],'cli_version':meta.get('cli_version'),'model_revision':None,'cost':None}
   for row in rows:
    v=row.get('payload',{});kind=v.get('type')
    if row['type']=='turn_context':run.update(observed_model=v.get('model'),reasoning_effort=v.get('effort'))
    if row['type']=='event_msg':
     if kind=='task_started':turns.append({'started_at':row['timestamp']})
     elif kind=='task_complete':
      completed.append(v.get('last_agent_message',''))
      if turns:turns[-1].update(finished_at=row['timestamp'],duration_ms=v.get('duration_ms'))
     elif kind=='token_count' and v.get('info'):run['usage']=v['info']['total_token_usage']
    if row['type']=='response_item' and kind in ('function_call','custom_tool_call'):
     raw=v.get('arguments',v.get('input',''));calls+=1
     e={'type':'tool_call','tool':v.get('name'),'call_id':v.get('call_id'),'timestamp':row['timestamp'],'input_sha256':hashlib.sha256(str(raw).encode()).hexdigest()}
     if str(folder) in str(raw) and not any(s in str(raw) for s in ('/home/','/etc/','/proc/','unblinding')):e['input']=raw;allowed.add(v.get('call_id'))
     else:e['redaction']='Outside fixture-read allowlist. Opaque inter-agent content is not decoded.'
     trace.append(e)
    elif row['type']=='response_item' and kind in ('function_call_output','custom_tool_call_output') and v.get('call_id') in allowed:
     trace.append({'type':'tool_result','call_id':v.get('call_id'),'timestamp':row['timestamp'],'output':v.get('output')})
   run.update(turns=turns,visible_tool_calls=calls,status='reading')
   if completed:
    (folder/'preflight.txt').write_text(completed[0]+'\n')
    try:
     ack=parse(completed[0]);chunks.verify_delivery(folder/'chunks',json.loads((folder/'chunks/index.json').read_text()),trace,ack,folder.name)
     run.update(status='ready',delivery={'complete_request_displayed':True,'model_confirmed_complete':True,'truncation_observed':False});dump(folder/'ack.json',ack)
    except Exception as e:run.update(status='delivery-failed',delivery_error=f'{type(e).__name__}: {e}')
   if len(completed)>=2:
    final=completed[-1];(folder/'response.txt').write_text(final+'\n');run['status']='completed'
    try:
     assert run.get('delivery',{}).get('model_confirmed_complete')
     data=parse(final)
     if suffix.startswith('judge_'):dump(folder/'reviews.json',data)
     else:
      assert isinstance(data,list) and len(data)==8
      assert {c['id'] for c in data}=={c['id'] for c in json.loads((ROOT/'cases.json').read_text())}
      assert all(isinstance(c['revision'],str) and c['revision'].strip() and isinstance(c['note'],str) for c in data)
      dump(folder/'responses.json',data)
     run['response_schema']='pass'
    except Exception as e:run.update(response_schema='fail',parse_error=f'{type(e).__name__}: {e}')
   dump(folder/'run.json',run);(folder/'trace.jsonl').write_text(''.join(json.dumps(e,ensure_ascii=False)+'\n' for e in trace))
   print(folder.name,run['status'],calls,run.get('response_schema',''),run.get('delivery_error',''))
if __name__=='__main__':capture()
