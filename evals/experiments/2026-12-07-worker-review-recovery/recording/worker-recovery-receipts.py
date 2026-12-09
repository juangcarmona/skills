import json
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-07-worker-review-recovery');source=Path('/home/juan/.codex/sessions/2026/12/02/rollout-2026-12-02T08-57-30-01a235f9-2489-7863-a226-05c3c9a11521.jsonl');records={}
for line in source.open():
 try:d=json.loads(line)
 except ValueError:continue
 v=d.get('payload',{});name=v.get('name','')
 if d.get('type')!='response_item' or not any(s in name for s in ['spawn_agent','followup_task']):continue
 try:a=json.loads(v.get('arguments','{}'))
 except ValueError:continue
 task=a.get('task_name',a.get('target','')).removeprefix('/root/')
 if not task.startswith('worker_recovery_'):continue
 records.setdefault(task.rsplit('_',1)[-1],[]).append(dict(timestamp=d['timestamp'],tool=name,arguments=a,call_id=v.get('call_id')))
for key,events in records.items():(P/key/'submitted-messages.json').write_text(json.dumps(events,indent=2)+'\n')
print('reviewer dispatches', {key:len(events) for key,events in records.items()})
