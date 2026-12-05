import json,hashlib,sys
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-05-coverage-and-artifacts')
def dump(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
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
rows=json.loads((P/'registry.json').read_text()); by={r['agent_task']:r for r in rows}
for f in Path('/home/juan/.codex/sessions/2026/12/05').glob('*.jsonl'):
 lines=f.read_text().splitlines()
 if not lines:continue
 meta=json.loads(lines[0]).get('payload',{});src=meta.get('source')
 if not isinstance(src,dict):continue
 spawn=src.get('subagent',{}).get('thread_spawn',{});agent=spawn.get('agent_path')
 if spawn.get('parent_thread_id')!='01a235f9-2489-7863-a226-05c3c9a11521' or agent not in by:continue
 r=by[agent];folder=P/'trials'/r['trial_id'];req=(folder/'request.txt').read_text();trace=[];allow=set();complete=[];turns=[];shown=False;calls=0
 for line in lines:
  d=json.loads(line);v=d.get('payload',{});kind=v.get('type')
  if d['type']=='turn_context':r['observed_model']=v.get('model')
  if d['type']=='event_msg':
   if kind=='task_started':turns.append({'started_at':d['timestamp']})
   elif kind=='task_complete':
    complete.append(v.get('last_agent_message',''))
    if turns:turns[-1].update(finished_at=d['timestamp'],duration_ms=v.get('duration_ms'))
   elif kind=='token_count' and v.get('info'):r['usage']=v['info']['total_token_usage']
  if d['type']=='response_item' and kind in ['function_call','custom_tool_call']:
   raw=v.get('arguments',v.get('input',''));calls+=1;e=dict(type='tool_call',timestamp=d['timestamp'],tool=v.get('name'),call_id=v.get('call_id'),input_sha256=hashlib.sha256(str(raw).encode()).hexdigest())
   if str(folder) in str(raw) and not any(x in str(raw) for x in ['/home/','/etc/','/proc/','~/.']):e['input']=raw;allow.add(v.get('call_id'))
   else:e['redaction']='Outside public trial allowlist.'
   trace.append(e)
  elif d['type']=='response_item' and kind in ['function_call_output','custom_tool_call_output'] and v.get('call_id') in allow:
   out=v.get('output');trace.append(dict(type='tool_result',timestamp=d['timestamp'],call_id=v.get('call_id'),output=out))
   if req in list(strings(out)) or any(req in s for s in strings(out)):shown=True
 r.update(session_id=meta.get('id'),cli_version=meta.get('cli_version'),turns=turns,visible_tool_calls=calls,delivery=dict(complete_request_displayed=shown,preflight_ack=complete[0] if complete else None))
 if complete:
  (folder/'preflight.txt').write_text(complete[0]+'\n');r['status']='ready' if shown and complete[0]==f'ACK {r["trial_id"]}' else 'delivery_failed'
 if len(complete)>=2:
  (folder/'response.txt').write_text(complete[-1]+'\n');r['response_sha256']=hashlib.sha256((folder/'response.txt').read_bytes()).hexdigest();r['status']='completed'
 dump(folder/'run.json',r);(folder/'trace.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in trace))
dump(P/'registry.json',rows)
from collections import Counter
print(dict(Counter(r['status'] for r in rows)))
for r in rows:
 if r['status']=='ready':print('READY',r['trial_id'],r['agent_task'])
if len(sys.argv)>1:
 start=int(sys.argv[1]);
 for r in rows[start-1:start+2]:print(r['trial_id'],r['requested_model'])
