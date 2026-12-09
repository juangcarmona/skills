"""Retain dispatch envelopes, not private parent conversation or opaque messages."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
parent=Path('/home/juan/.codex/sessions/2026/12/02/rollout-2026-12-02T08-57-30-01a235f9-2489-7863-a226-05c3c9a11521.jsonl')
rows=[]
with parent.open() as stream:
 for line in stream:
  if 'editorial_' not in line:continue
  row=json.loads(line);v=row.get('payload',{});name=v.get('name','')
  if row.get('type')!='response_item' or v.get('type')!='function_call' or not name.endswith(('spawn_agent','followup_task')):continue
  raw=v.get('arguments','')
  try:args=json.loads(raw)
  except (ValueError,TypeError):continue
  key=args.get('task_name',args.get('target',''))
  if not key.startswith(('editorial_','/root/editorial_')):continue
  message=args.get('message','');folder=ROOT/('grading' if 'judge_' in key else 'generation')/key.rsplit('/',1)[-1].removeprefix('editorial_').replace('_','-')
  if not folder.is_dir():continue
  planned=json.loads((folder/'submitted-messages.json').read_text())[0 if name.endswith('spawn_agent') else 1]['message']
  rows.append({'timestamp':row['timestamp'],'tool':name,'task':key,'settings':{k:v for k,v in args.items() if k!='message'},'message_sha256':hashlib.sha256(message.encode()).hexdigest(),'planned_message_sha256':hashlib.sha256(planned.encode()).hexdigest(),'message_matches_planned':message==planned,'message_encoding':'opaque; not decrypted' if message.startswith('gAAAA') else 'plaintext','call_id':v.get('call_id')})
(ROOT/'parent-receipts.json').write_text(json.dumps(rows,indent=2)+'\n')
print('dispatches',len(rows))
