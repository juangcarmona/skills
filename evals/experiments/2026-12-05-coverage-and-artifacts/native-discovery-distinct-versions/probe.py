import json,os,subprocess,tempfile,selectors,time,shutil
from pathlib import Path
R=Path('/srv/workspaces/skills-engineering');P=R/'evals/runs/2026-12-05-coverage-and-artifacts';out=P/'native-discovery-distinct-versions';out.mkdir(exist_ok=True)
home=os.environ['HOME'];results=[]
for scenario in ['collision']:
 with tempfile.TemporaryDirectory(prefix='skills-native-') as td:
  t=Path(td);h=t/'home';h.mkdir();pr=t/'project';pr.mkdir()
  skill='assess-readiness'
  if scenario in ['project','collision','empty-home-project']:
   dest=pr/'.agents/skills'/skill;dest.parent.mkdir(parents=True);shutil.copytree(R/'skills'/skill,dest)
  if scenario in ['personal','collision']:
   dest=h/'.agents/skills'/skill;dest.parent.mkdir(parents=True);shutil.copytree(R/'skills'/skill,dest)
   # Public synthetic collision marker, never represented as a released skill.
   f=dest/'SKILL.md';f.write_text(f.read_text().replace('version: "0.1.0"','version: "0.0.0"').replace('description: Assess whether','description: Synthetic collision fixture version 0.0.0. Assess whether'))
   (out/'personal-SKILL.md').write_text(f.read_text())
   (out/'project-SKILL.md').write_text((pr/'.agents/skills'/skill/'SKILL.md').read_text())
  command=['bwrap','--unshare-user','--unshare-pid','--unshare-net','--unshare-ipc','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--bind',str(h),home,'--bind',str(pr),'/project','--setenv','HOME',home,'--setenv','PATH','/usr/local/bin:/usr/bin','--chdir','/project','/usr/local/bin/codex','app-server']
  p=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
  sel=selectors.DefaultSelector();sel.register(p.stdout,selectors.EVENT_READ);messages=[]
  def send(x):p.stdin.write(json.dumps(x)+'\n');p.stdin.flush()
  def until(i):
   end=time.monotonic()+15
   while time.monotonic()<end:
    if not sel.select(0.5):continue
    line=p.stdout.readline()
    if not line:raise RuntimeError('server exited')
    row=json.loads(line);messages.append(row)
    if row.get('id')==i:return row
   raise TimeoutError('native discovery timed out')
  try:
   send(dict(method='initialize',id=0,params=dict(clientInfo=dict(name='skills-evaluation',title='Skills evaluation',version='0.1.0'),capabilities=dict(experimentalApi=True))))
   initialized=until(0);send(dict(method='initialized',params={}))
   req=dict(method='skills/list',id=1,params=dict(cwds=['/project'],forceReload=True));send(req);response=until(1)
   results.append(dict(scenario=scenario,request=req,response=response,status='completed',home_value_unchanged=True,network='unshared',model_turns=0))
  except Exception as e:results.append(dict(scenario=scenario,status='failed',error=str(e),model_turns=0))
  finally:
   p.terminate()
   try:_,stderr=p.communicate(timeout=3)
   except subprocess.TimeoutExpired:p.kill();_,stderr=p.communicate()
  # Only public skill names/paths and protocol response; omit stderr with environment details.
  (out/(scenario+'.json')).write_text(json.dumps(results[-1],indent=2)+'\n')
(out/'results.json').write_text(json.dumps(dict(runtime=subprocess.check_output(['codex','--version'],text=True).strip(),source='https://learn.chatgpt.com/docs/app-server',source_checked='2026-12-05',scenarios=results,limitations=['Discovery only; no native activation/instruction-following claim.','Synthetic isolated home, not installed into actual user profile.','Claude and Copilot are not tested.']),indent=2)+'\n')
for r in results:print(r['scenario'],r['status'],json.dumps(r.get('response',r.get('error'))))
