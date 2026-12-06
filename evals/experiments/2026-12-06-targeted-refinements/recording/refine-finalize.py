import json, hashlib, shutil
from pathlib import Path
from datetime import datetime
p=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-06-targeted-refinements')
def read(f): return json.loads(f.read_text())
def dump(f,v): f.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
runs=[read(f) for f in p.glob('trials/*/run.json')]+[read(f) for f in p.glob('grading/*/run.json')]
assert len(runs)==28 and all(r['status']=='completed' for r in runs)
assert read(p/'grading/4/run.json')['review_schema']=='pass'
m=read(p/'manifest.json');m['status']='completed-with-review-recovery'
m['finished_at']=max(t['finished_at'] for r in runs for t in r['turns'])
m['actual_turns']=sum(len(r['turns']) for r in runs)
m['elapsed_seconds']=(datetime.fromisoformat(m['finished_at'].replace('Z','+00:00'))-datetime.fromisoformat(m['started_at'].replace('Z','+00:00'))).total_seconds()
assert m['actual_turns']==56 and m['elapsed_seconds']<=2700
dump(p/'manifest.json',m)
for source in ['/tmp/refine-grade-capture.py','/tmp/refine-parent-receipts.py','/tmp/refine-capture.py']:
 shutil.copyfile(source,p/'recording'/Path(source).name)
shutil.copyfile(__file__,p/'recording/refine-finalize.py')
selected=[f for f in p.rglob('*') if f.is_file() and '__pycache__' not in f.parts and (f.parts[len(p.parts)] in ['trials','grading','recording'] or f.name in ['manifest.json','registry.json','dispatch-incidents.json','review-recovery.md'])]
dump(p/'evidence-sha256.json',{str(f.relative_to(p)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(selected)})
print(m['elapsed_seconds'],m['actual_turns'],'turns',len(selected),'hashed files')
