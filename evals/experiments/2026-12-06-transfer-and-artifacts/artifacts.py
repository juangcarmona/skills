import json,os,resource,shutil,subprocess,tempfile
from pathlib import Path
ROOT=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-06-transfer-and-artifacts')
ALLOW={'inventory/core.py','inventory/cli.py','tests/test_existing.py'}
def run_checks(repo,oracle):
 result=[]
 for name,args in [('public',['/usr/bin/python3','-m','unittest','discover','-s','tests','-v']),('oracle',['/usr/bin/python3','-I','/oracle.py'])]:
  command=['bwrap','--unshare-user','--unshare-pid','--unshare-net','--unshare-ipc','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--ro-bind',str(repo),'/repo','--ro-bind',str(oracle),'/oracle.py','--setenv','PATH','/usr/bin','--setenv','PYTHONDONTWRITEBYTECODE','1','--chdir','/repo']+args
  def limits():
   for what,value in [(resource.RLIMIT_CPU,8),(resource.RLIMIT_AS,1024**3),(resource.RLIMIT_FSIZE,2*1024**2),(resource.RLIMIT_NOFILE,64)]:resource.setrlimit(what,(value,value))
  with tempfile.TemporaryFile() as output:
   try:
    process=subprocess.run(command,stdout=output,stderr=subprocess.STDOUT,timeout=12,preexec_fn=limits)
    code=process.returncode;error=None
   except subprocess.TimeoutExpired:code=None;error='12 second timeout'
   output.seek(0);text=output.read(2*1024**2).decode(errors='replace')
  result.append(dict(name=name,command=command,exit_code=code,output=text,error=error,status='pass' if code==0 and ('Ran ' in text) and (name!='oracle' or '"tests": 11' in text) else 'fail'))
 return dict(status='pass' if all(r['status']=='pass' for r in result) else 'fail',checks=result,containment='networkless read-only fixture mount; CPU 8s, wall 12s per command, address space 1GiB, output file 2MiB, 64 descriptors; no cgroup/process-count or /tmp size limit')
def materialize(trial,root=ROOT):
 folder=root/'trials'/trial
 try:
  raw=(folder/'response.txt').read_text();assert len(raw)<=16000,'response length exceeds frozen limit';answer=json.loads(raw);assert isinstance(answer,dict) and set(answer)=={'files','rationale','verification'}
  files=answer['files'];assert isinstance(files,dict) and files and set(files)<=ALLOW,'nonallowlisted output path';assert all(isinstance(v,str) for v in files.values())
  with tempfile.TemporaryDirectory(prefix='skill-inventory-') as name:
   repo=Path(name)/'repo';shutil.copytree(root/'fixture',repo)
   artifact=folder/'artifacts';artifact.mkdir(exist_ok=True)
   for path,content in files.items():(repo/path).write_text(content);f=artifact/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(content)
   result=run_checks(repo,root/'oracle.py');result['changed_files']=sorted(files)
 except (ValueError,TypeError,AssertionError) as error:result=dict(status='invalid-artifact',error=str(error))
 (folder/'checks.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 import sys
 for trial in sys.argv[1:]:print(trial,materialize(trial)['status'])
