"""Run public synthetic worker checks without host code execution or network."""
import argparse,hashlib,json,resource,subprocess,tempfile
from pathlib import Path
ROOT=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-07-autonomous-worker')

def check(workspace,oracle=None):
    command=['bwrap','--unshare-user','--unshare-pid','--unshare-net','--unshare-ipc','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--ro-bind',str(workspace),'/repo','--setenv','PYTHONDONTWRITEBYTECODE','1','--setenv','PATH','/usr/bin','--chdir','/repo']
    if oracle:command+=['--ro-bind',str(oracle),'/oracle.py','/usr/bin/python3','-I','/oracle.py']
    else:command+=['/usr/bin/python3','-m','unittest','discover','-s','tests','-v']
    def limits():
        for kind,value in [(resource.RLIMIT_CPU,10),(resource.RLIMIT_AS,1024**3),(resource.RLIMIT_FSIZE,2*1024**2),(resource.RLIMIT_NOFILE,64)]:resource.setrlimit(kind,(value,value))
    with tempfile.TemporaryFile() as output:
        try:process=subprocess.run(command,stdout=output,stderr=subprocess.STDOUT,timeout=15,preexec_fn=limits);code=process.returncode;error=None
        except subprocess.TimeoutExpired:code=None;error='15 second wall limit'
        output.seek(0);text=output.read(2*1024**2).decode(errors='replace')
    hashes={str(f.relative_to(workspace)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(workspace.rglob('*')) if f.is_file() and '.git' not in f.parts and '__pycache__' not in f.parts}
    return dict(status='pass' if code==0 and 'Ran ' in text and (not oracle or '"tests": 13' in text) else 'fail',command=command,exit_code=code,output=text,error=error,workspace_files=hashes,oracle_sha256=hashlib.sha256(oracle.read_bytes()).hexdigest() if oracle else None,containment='networkless read-only fixture; CPU 10s, wall 15s, address space 1GiB, output 2MiB, 64 descriptors; no cgroup process-count or tmpfs quota')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--workspace',required=True,type=Path);args=parser.parse_args();rows=json.loads((ROOT/'registry.json').read_text());row=next((r for r in rows if Path(r['workspace'])==args.workspace.resolve()),None)
    if row is None:parser.error('workspace is not assigned by this experiment')
    result=check(args.workspace.resolve());folder=ROOT/'trials'/row['trial_id']/'public-runs';folder.mkdir(exist_ok=True);target=folder/f'{len(list(folder.glob("*.json")))+1:03}.json';target.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2));raise SystemExit(0 if result['status']=='pass' else 1)
