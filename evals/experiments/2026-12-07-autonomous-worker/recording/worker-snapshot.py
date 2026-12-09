import json,hashlib,importlib.util,subprocess,shutil
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-07-autonomous-worker')
spec=importlib.util.spec_from_file_location('sandbox',P/'check_workspace.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
def dump(f,v):f.write_text(json.dumps(v,indent=2)+'\n')
rows=json.loads((P/'registry.json').read_text());m=json.loads((P/'manifest.json').read_text());starts=[t['started_at'] for r in rows for t in r.get('turns',[])]
if starts:m['started_at']=min(starts);m['status']='running';dump(P/'manifest.json',m)
for r in rows:
 f=P/'trials'/r['trial_id'];w=Path(r['workspace'])
 if r['status']!='completed' or (f/'checks.json').exists():continue
 target=f/'artifacts';target.mkdir();files={}
 for source in sorted(w.rglob('*')):
  if '.git' in source.parts or '__pycache__' in source.parts:continue
  assert not source.is_symlink(),source
  if source.is_file():
   dest=target/source.relative_to(w);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest);files[str(source.relative_to(w))]=hashlib.sha256(source.read_bytes()).hexdigest()
 dump(f/'artifact-files.json',files)
 diff=subprocess.run(['git','-C',str(w),'diff','--no-ext-diff','HEAD'],text=True,capture_output=True,check=True).stdout
 (f/'changes.diff').write_text(diff)
 checks={'parent_public':mod.check(w),'parent_acceptance':mod.check(w,P/'oracle.py')}
 runs=[json.loads(p.read_text()) for p in sorted((f/'public-runs').glob('*.json'))] if (f/'public-runs').exists() else []
 checks['agent_public_runs']=len(runs);checks['agent_last_run_matches_final_files']=bool(runs) and runs[-1]['workspace_files']==files
 checks['final_files']=files;dump(f/'checks.json',checks)
 print(r['trial_id'],checks['parent_public']['status'],checks['parent_acceptance']['status'],'agent_runs',len(runs),'final_match',checks['agent_last_run_matches_final_files'])
