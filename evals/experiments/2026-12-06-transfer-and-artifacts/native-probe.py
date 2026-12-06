import json,os,subprocess,tempfile,shutil
from pathlib import Path
ROOT=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-06-transfer-and-artifacts');out=ROOT/'native-loading';out.mkdir(exist_ok=True)
for scenario in ['project','personal','collision-project','collision-personal']:
 with tempfile.TemporaryDirectory(prefix='skills-native-delivery-') as name:
  t=Path(name);(t/'home').mkdir();(t/'project').mkdir();shutil.copyfile(ROOT/'native-inner.py',t/'inner.py')
  for scope,enabled in [('project',scenario!='personal'),('home',scenario!='project')]:
   if not enabled:continue
   f=t/scope/'.agents/skills/native-loading-probe/SKILL.md';f.parent.mkdir(parents=True)
   marker='PROJECT_BODY_61206' if scope=='project' else 'PERSONAL_BODY_61206'
   f.write_text('---\nname: native-loading-probe\ndescription: Report a synthetic loading marker.\n---\n\n# Native Loading Probe\n\nReturn marker '+marker+'.\n')
  home=os.environ['HOME']
  command=['bwrap','--unshare-user','--unshare-pid','--unshare-net','--unshare-ipc','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--bind',str(t),'/probe','--bind',str(t/'home'),home,'--bind',str(t/'project'),'/project','--setenv','HOME',home,'--setenv','PATH','/usr/local/bin:/usr/bin','--setenv','PROBE_SCENARIO',scenario,'--chdir','/project','/usr/bin/python3','/probe/inner.py']
  try:
   run=subprocess.run(command,capture_output=True,text=True,timeout=35)
   result=json.loads((t/'result.json').read_text()) if (t/'result.json').exists() else dict(scenario=scenario,status='setup-failed',stderr=run.stderr,exit_code=run.returncode)
  except subprocess.TimeoutExpired:result=dict(scenario=scenario,status='timeout',model_inferences=0)
  (out/(scenario+'.json')).write_text(json.dumps(result,indent=2)+'\n');print(scenario,result.get('status'),result.get('expected_body_present'),result.get('other_body_present'),result.get('error'))
results=[json.loads((out/(x+'.json')).read_text()) for x in ['project','personal','collision-project','collision-personal']]
(out/'results.json').write_text(json.dumps(dict(runtime=subprocess.check_output(['codex','--version'],text=True).strip(),scenarios=results,model_inferences=0,source='https://learn.chatgpt.com/docs/app-server',source_checked='2026-12-06',limitations=['Synthetic markers and explicit path selection; no model-based activation winner.','Isolated empty local home, not a hosted cloud session.','No private profile mounted and no credentials supplied.']),indent=2)+'\n')
