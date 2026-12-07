import json
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-06-transfer-and-artifacts')
f=Path('/home/juan/.codex/sessions/2026/12/02/rollout-2026-12-02T08-57-30-01a235f9-2489-7863-a226-05c3c9a11521.jsonl');records={};rejected=[]
for line in f.open():
 try:d=json.loads(line)
 except ValueError:continue
 v=d.get('payload',{});name=v.get('name','')
 if d.get('type')!='response_item':continue
 if not any(n in name for n in ['spawn_agent','followup_task']):continue
 try:a=json.loads(v.get('arguments','{}'))
 except ValueError:continue
 task=a.get('task_name',a.get('target','')).removeprefix('/root/')
 if not task.startswith('transfer_'):continue
 if 'spawn_agent' in name and not a.get('message'):
  rejected.append(dict(timestamp=d['timestamp'],tool=name,arguments=a,call_id=v.get('call_id'),outcome='Schema rejection before agent creation; no inference.'));continue
 records.setdefault(task,[]).append(dict(timestamp=d['timestamp'],tool=name,arguments=a,call_id=v.get('call_id')))
for task,events in records.items():
 folder=P/'grading'/task.removeprefix('transfer_grade_') if task.startswith('transfer_grade_') else P/'trials'/('t'+task.removeprefix('transfer_'))
 (folder/'submitted-messages.json').write_text(json.dumps(events,indent=2,ensure_ascii=False)+'\n')
print('Dispatch receipts:',len(records),'events',sum(map(len,records.values())))

(P/'dispatch-incidents.json').write_text(json.dumps(rejected,indent=2)+'\n')
