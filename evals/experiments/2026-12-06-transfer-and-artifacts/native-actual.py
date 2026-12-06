import hashlib,json,os,subprocess,tempfile,shutil
from pathlib import Path
ROOT=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-06-transfer-and-artifacts');out=ROOT/'native-loading';source=Path('/srv/workspaces/skills-engineering/skills/write-for-llms')
def strings(x):
 if isinstance(x,str):yield x
 elif isinstance(x,dict):
  for v in x.values():yield from strings(v)
 elif isinstance(x,list):
  for v in x:yield from strings(v)
with tempfile.TemporaryDirectory(prefix='skill-native-actual-') as name:
 t=Path(name);(t/'home').mkdir();(t/'project').mkdir();dest=t/'project/.agents/skills/write-for-llms';dest.parent.mkdir(parents=True);shutil.copytree(source,dest)
 text=(ROOT/'native-inner.py').read_text().replace('native-loading-probe','write-for-llms');(t/'inner.py').write_text(text)
 home=os.environ['HOME'];command=['bwrap','--unshare-user','--unshare-pid','--unshare-net','--unshare-ipc','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--bind',str(t),'/probe','--bind',str(t/'home'),home,'--bind',str(t/'project'),'/project','--setenv','HOME',home,'--setenv','PATH','/usr/local/bin:/usr/bin','--setenv','PROBE_SCENARIO','project','--chdir','/project','/usr/bin/python3','/probe/inner.py']
 run=subprocess.run(command,capture_output=True,text=True,timeout=35);result=json.loads((t/'result.json').read_text());result.pop('expected_body_present',None);result.pop('other_body_present',None)
 full=(source/'SKILL.md').read_text();body=full.split('---',2)[-1].strip();result.update(scenario='project-actual-write-for-llms',entry_sha256=hashlib.sha256(full.encode()).hexdigest(),body_sha256=hashlib.sha256(body.encode()).hexdigest(),complete_body_present=any(body in s for s in strings(result['captured'])),limitation='Explicit real entrypoint delivery only; references are installed but no model executes or requests them.')
 (out/'project-actual-write-for-llms.json').write_text(json.dumps(result,indent=2)+'\n');print(result['status'],result['complete_body_present'])
