import json,subprocess,tempfile,shutil,re,resource,hashlib,time
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-05-coverage-and-artifacts')
def limits():
 resource.setrlimit(resource.RLIMIT_CPU,(3,3));resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2));resource.setrlimit(resource.RLIMIT_FSIZE,(1024**2,1024**2));resource.setrlimit(resource.RLIMIT_NOFILE,(64,64))
def run(folder,kind):
 command=['bwrap','--unshare-user','--unshare-pid','--unshare-net','--unshare-ipc','--die-with-parent','--new-session','--clearenv','--cap-drop','ALL','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--ro-bind',str(folder),'/work','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--chdir','/work','/usr/bin/python3','-I','/work/oracle.py',kind]
 start=time.monotonic()
 try:
  r=subprocess.run(command,capture_output=True,text=True,timeout=8,preexec_fn=limits)
  return dict(status='pass' if r.returncode==0 else 'fail',exit_code=r.returncode,stdout=r.stdout[:12000],stderr=r.stderr[:12000],duration_seconds=time.monotonic()-start,command=command,network='unshared',filesystem='read-only public trial directory + system runtimes; no host home/repository',limits=dict(cpu_seconds=3,address_space_bytes=256*1024**2,wall_seconds=8))
 except subprocess.TimeoutExpired:return dict(status='timeout',duration_seconds=time.monotonic()-start)
def dump(f,x):f.write_text(json.dumps(x,indent=2)+'\n')
oracle=Path('/tmp/coverage-oracles.py').read_bytes();assert hashlib.sha256(oracle).hexdigest()==json.loads((P/'manifest.json').read_text())['artifact_oracle_sha256']
# Control validation precedes execution of candidate modules; oracle itself was frozen before model dispatch.
control=P/'artifact-controls';control.mkdir(exist_ok=True)
valid={'window':'def window(events,start,end):\n if start>end: raise ValueError()\n return [p for t,p in events if start<=t<end]\n','select_jobs':'def select_jobs(jobs,limit):\n if type(limit) is not int or limit<0: raise ValueError()\n if limit==0: return []\n result=[]\n for job in jobs:\n  if job["enabled"] is True:\n   result.append(job)\n   if len(result)==limit: break\n return result\n'}
controls=[]
for kind in valid:
 for quality,code in [('valid',valid[kind]),('invalid',f'def {kind}(*args): return []\n')]:
  folder=control/f'{kind}-{quality}';folder.mkdir(exist_ok=True);(folder/'candidate.py').write_text(code);(folder/'oracle.py').write_bytes(oracle);result=json.loads((folder/'checks.json').read_text()) if (folder/'checks.json').exists() else run(folder,kind);dump(folder/'checks.json',result);controls.append(dict(kind=kind,quality=quality,observed=result['status'],expected='pass' if quality=='valid' else 'fail'))
assert all(c['observed']==c['expected'] for c in controls),controls
dump(control/'results.json',controls)
rows=json.loads((P/'registry.json').read_text());cases={c['id']:c for c in json.loads((P/'cases.json').read_text())};results=[]
for row in rows:
 kind=cases[row['case_id']]['artifact']
 if not kind or row['status']!='completed':continue
 folder=P/'trials'/row['trial_id'];a=folder/'artifacts';a.mkdir(exist_ok=True)
 if (folder/'checks.json').exists():
  result=json.loads((folder/'checks.json').read_text());results.append(dict(trial_id=row['trial_id'],case_id=row['case_id'],condition=row['condition'],status=result['status']));continue
 fences=re.findall(r'^```python\s*\n(.*?)^```\s*$',(folder/'response.txt').read_text(),re.M|re.S)
 if len(fences)!=1:result=dict(status='extraction-failed',python_fences=len(fences))
 else:
  (a/'candidate.py').write_text(fences[0]);(a/'oracle.py').write_bytes(oracle);result=run(a,kind)
 dump(folder/'checks.json',result);results.append(dict(trial_id=row['trial_id'],case_id=row['case_id'],condition=row['condition'],status=result['status']))
dump(P/'artifact-results.json',results);print('Controls:',controls);print('Candidate modules:',results)
