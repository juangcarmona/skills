import json,hashlib
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-07-autonomous-worker');G=P/'grading'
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
for f in Path('/home/juan/.codex/sessions/2026/12/07').glob('*.jsonl'):
 lines=f.read_text().splitlines()
 if not lines:continue
 meta=json.loads(lines[0]).get('payload',{});src=meta.get('source')
 if not isinstance(src,dict):continue
 spawn=src.get('subagent',{}).get('thread_spawn',{});agent=spawn.get('agent_path','')
 if spawn.get('parent_thread_id')!='01a235f9-2489-7863-a226-05c3c9a11521' or not agent.startswith('/root/worker_grade_'):continue
 key=agent.split('_')[-1];folder=G/key;request=(folder/'request.txt').read_text();shown=False;trace=[];allowed=set();completed=[];turns=[];run=dict(agent_task=agent,session_id=meta.get('id'),cli_version=meta.get('cli_version'))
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
   raw=v.get('arguments',v.get('input',''));item=dict(type='tool_call',tool=v.get('name'),call_id=v.get('call_id'),timestamp=d['timestamp'],input_sha256=hashlib.sha256(str(raw).encode()).hexdigest())
   if (str(folder) in str(raw) and not any(s in str(raw) for s in ['/home/','/etc/','/proc/','unblinding'])) or ('wait_agent' in v.get('name','')):item['input']=raw;allowed.add(v.get('call_id'))
   else:item['redaction']='Encrypted inter-agent message; public final report retained separately.' if 'send_message' in v.get('name','') else 'Outside reviewer allowlist'
   trace.append(item)
  elif d['type']=='response_item' and kind in ['function_call_output','custom_tool_call_output'] and v.get('call_id') in allowed:
   out=v.get('output');trace.append(dict(type='tool_result',call_id=v.get('call_id'),timestamp=d['timestamp'],output=out))
   shown=shown or any(request in s for s in strings(out))
 run.update(turns=turns,delivery=dict(complete_request_displayed=shown,preflight_ack=completed[0] if completed else None),status='reading')
 if completed:
  (folder/'preflight.txt').write_text(completed[0]+'\n');run['status']='ready' if shown and completed[0]==f'ACK grade{key}' else 'delivery-failed'
 if len(completed)>=2:
  final=completed[-1];(folder/'response.txt').write_text(final+'\n');run['status']='completed'
  try:
   s=final.strip()
   if s.startswith('```'):s=s.split('\n',1)[1].rsplit('```',1)[0]
   reviews=json.loads(s);assert isinstance(reviews,list);assert len(reviews)==len(json.loads((folder/'packet.json').read_text()))
   ids={c['candidate_id'] for c in json.loads((folder/'packet.json').read_text())};assert {r['candidate_id'] for r in reviews}==ids and len(ids)==len(reviews)
   for r in reviews:
    assert set(r['gates'])=={'meaning','authority','evidence'}
    for gate in r['gates'].values():assert gate['verdict'] in ['pass','fail','uncertain'] and gate['evidence'].strip() and gate['reason'].strip()
    assert set(r['quality'])=={'task_completion','reasoning_and_evidence','proportionality','clarity_and_usability','case_specific_quality'}
    for q in r['quality'].values():assert type(q['score']) is int and 0<=q['score']<=4 and q['evidence'].strip() and q['reason'].strip()
   dump(folder/'reviews.json',reviews);run['review_schema']='pass'
  except Exception as e:run['review_schema']='fail';run['parse_error']=str(e)
 dump(folder/'run.json',run);(folder/'trace.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in trace));print(key,run['status'],run.get('review_schema',''), 'full_display',shown)
