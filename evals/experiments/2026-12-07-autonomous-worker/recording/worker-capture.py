import hashlib,json
from pathlib import Path
ROOT=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-07-autonomous-worker')
def dump(f,v):f.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def strings(x):
 if isinstance(x,str):
  yield x
  try:y=json.loads(x)
  except (ValueError,TypeError):return
  if y!=x:yield from strings(y)
 elif isinstance(x,dict):
  for v in x.values():yield from strings(v)
 elif isinstance(x,list):
  for v in x:yield from strings(v)
rows=json.loads((ROOT/'registry.json').read_text());by={r['agent_task']:r for r in rows}
for f in Path('/home/juan/.codex/sessions/2026/12/07').glob('*.jsonl'):
 lines=f.read_text().splitlines()
 if not lines:continue
 meta=json.loads(lines[0]).get('payload',{});source=meta.get('source')
 if not isinstance(source,dict):continue
 spawn=source.get('subagent',{}).get('thread_spawn',{});agent=spawn.get('agent_path')
 if spawn.get('parent_thread_id')!='01a235f9-2489-7863-a226-05c3c9a11521' or agent not in by:continue
 r=by[agent];folder=ROOT/'trials'/r['trial_id'];request=(folder/'request.txt').read_text();trace=[];allow=set();complete=[];turns=[];shown=False;calls=0
 for line in lines:
  item=json.loads(line);v=item.get('payload',{});kind=v.get('type')
  if item['type']=='turn_context':r['observed_model']=v.get('model')
  if item['type']=='event_msg':
   if kind=='task_started':turns.append(dict(started_at=item['timestamp']))
   elif kind=='task_complete':
    complete.append(v.get('last_agent_message',''))
    if turns:turns[-1].update(finished_at=item['timestamp'],duration_ms=v.get('duration_ms'))
   elif kind=='token_count' and v.get('info'):r['usage']=v['info']['total_token_usage']
  if item['type']=='response_item' and kind in ['function_call','custom_tool_call']:
   raw=v.get('arguments',v.get('input',''));calls+=1;e=dict(type='tool_call',timestamp=item['timestamp'],tool=v.get('name'),call_id=v.get('call_id'),input_sha256=hashlib.sha256(str(raw).encode()).hexdigest())
   if str(folder) in str(raw) or r['workspace'] in str(raw):e['input']=raw;allow.add(v.get('call_id'))
   else:e['redaction']='Encrypted inter-agent message; public final report retained separately.' if 'send_message' in v.get('name','') else 'Outside assigned public request/workspace allowlist.'
   trace.append(e)
  elif item['type']=='response_item' and kind in ['function_call_output','custom_tool_call_output'] and v.get('call_id') in allow:
   output=v.get('output');trace.append(dict(type='tool_result',timestamp=item['timestamp'],call_id=v.get('call_id'),output=output));shown=shown or any(request in s for s in strings(output))
 r.update(session_id=meta.get('id'),cli_version=meta.get('cli_version'),turns=turns,visible_tool_calls=calls,delivery=dict(complete_request_displayed=shown,preflight_ack=complete[0] if complete else None))
 if complete:
  (folder/'preflight.txt').write_text(complete[0]+'\n');r['status']='ready' if shown and complete[0]==f'ACK {r["trial_id"]}' else 'delivery-failed'
 if len(complete)>=2:
  (folder/'response.txt').write_text(complete[-1]+'\n');r['response_sha256']=hashlib.sha256((folder/'response.txt').read_bytes()).hexdigest();r['status']='completed'
 dump(folder/'run.json',r);(folder/'trace.jsonl').write_text(''.join(json.dumps(e,ensure_ascii=False)+'\n' for e in trace))
dump(ROOT/'registry.json',rows)
from collections import Counter
print(dict(Counter(r['status'] for r in rows)))
for r in rows:
 if r['status']=='ready':print('READY',r['trial_id'],r['agent_task'])
print('calls',[(r['trial_id'],r.get('visible_tool_calls')) for r in rows if r.get('visible_tool_calls')])
