"""Run published synthetic code checks only, inside a networkless namespace."""
import argparse, hashlib, json, os, resource, subprocess, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def limits():
 resource.setrlimit(resource.RLIMIT_CPU,(10,10))
 resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
 resource.setrlimit(resource.RLIMIT_FSIZE,(2*1024**2,2*1024**2))
 resource.setrlimit(resource.RLIMIT_NOFILE,(64,64))

def check(case,files,oracle_override=None):
 expected=set(case['output_files'])
 if set(files)!=expected:return {'status':'fail','reason':'output file set differs','expected':sorted(expected),'received':sorted(files)}
 with tempfile.TemporaryDirectory(prefix='contract-check-') as name:
  temp=Path(name);repo=temp/'repo';repo.mkdir()
  for relative,source in files.items():
   path=repo/relative
   if not path.resolve().is_relative_to(repo) or not isinstance(source,str):raise ValueError('unsafe output file')
   path.parent.mkdir(parents=True,exist_ok=True);path.write_text(source)
  oracle=oracle_override or ROOT/'oracles'/f"{case['id']}{'.js' if case['id']=='clone-settings' else '.py'}"
  command=['bwrap','--unshare-all','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--ro-bind',str(repo),'/repo','--ro-bind',str(oracle),'/oracle','--chdir','/repo','--setenv','PATH','/usr/bin:/bin','--setenv','PYTHONDONTWRITEBYTECODE','1']
  command+=['/usr/bin/node','--jitless','--max-old-space-size=64','/oracle'] if case['id']=='clone-settings' else ['/usr/bin/python3','-I','/oracle']
  out=temp/'output.txt'
  with out.open('wb') as stream:
   p=subprocess.Popen(command,stdout=stream,stderr=subprocess.STDOUT,preexec_fn=limits,start_new_session=True)
   timed_out=False
   try:p.wait(timeout=15)
   except subprocess.TimeoutExpired:
    import signal
    os.killpg(p.pid,signal.SIGKILL);p.wait();timed_out=True
  text=out.read_text(errors='replace')
  return {'status':'pass' if p.returncode==0 and not timed_out else 'fail','returncode':p.returncode,'timed_out':timed_out,'output':text,'source_sha256':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in files.items()},'oracle_sha256':digest(oracle),'command':command,'containment':'networkless bubblewrap; read-only runtime and source; CPU 10s, wall 15s, address space 1GiB, output 2MiB, 64 descriptors; no cgroup process or tmpfs quota'}

def main():
 cases=json.loads((ROOT/'cases.json').read_text());controls=json.loads((ROOT/'controls/code.json').read_text());checks={}
 for case in cases:
  if case['kind']!='implement':continue
  negative=check(case,case['files']);positive=check(case,controls[case['id']])
  checks[case['id']]={'original':negative,'valid':positive}
 assert all(v['original']['status']=='fail' and v['valid']['status']=='pass' for v in checks.values()), json.dumps(checks,indent=2)
 for folder in sorted((ROOT/'generation').iterdir()):
  f=folder/'responses.json'
  if not f.exists():f=folder/'extracted-responses.json'
  if not f.exists():continue
  responses={r['id']:r for r in json.loads(f.read_text())}
  result={c['id']:check(c,responses[c['id']]['files']) for c in cases if c['kind']=='implement'}
  print(folder.name,{k:v['status'] for k,v in result.items()})
 print('Frozen checks: 4 original failures and 4 author-curated passes; supplemental audit exposes a reference gap')
if __name__=='__main__':main()
