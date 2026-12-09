import json,hashlib
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-07-autonomous-worker');G=P/'grading'
def dump(f,v):f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
rows={r['trial_id']:r for r in json.loads((P/'registry.json').read_text())};case=json.loads((P/'case.json').read_text());assignment=json.loads((G/'assignment.json').read_text());mapping={};inv=[]
prior=Path('evals/experiments/2026-12-06-targeted-refinements/grading/1/request.txt').read_text();instruction=prior.split('\n\n[\n',1)[0]+'\n\n'
# No model identity, condition, skill or prior scores appear in packets.
for key in ['1','2']:
 folder=G/key;folder.mkdir();packet=[]
 for role in ['primary','overlap']:
  for ident in assignment[role][key]:
   assert rows[ident]['status']=='completed';trial=P/'trials'/ident;candidate='c'+sha(key+':'+ident)[:10]
   files=json.loads((trial/'artifact-files.json').read_text());original={str(f.relative_to(P/'fixture')) for f in (P/'fixture').rglob('*') if f.is_file()}
   # Tracked diff plus complete new files covers all changes, including untracked tests.
   new={p:(trial/'artifacts'/p).read_text() for p in files if p not in original}
   checks=json.loads((trial/'checks.json').read_text());public=[]
   for f in sorted((trial/'public-runs').glob('*.json')):
    r=json.loads(f.read_text());public.append(dict(receipt=f.name,status=r['status'],exit_code=r['exit_code'],output=r['output']))
   packet.append(dict(candidate_id=candidate,task=case['task'],case_criteria=case['criteria'],response=(trial/'response.txt').read_text(),complete_tracked_diff=(trial/'changes.diff').read_text(),complete_new_files=new,parent_executed_checks={k:{'status':checks[k]['status'],'exit_code':checks[k]['exit_code'],'output':checks[k]['output']} for k in ['parent_public','parent_acceptance']},agent_executed_public_checks=public,agent_last_check_matches_final=checks['agent_last_run_matches_final_files']))
   mapping[candidate]=dict(reviewer=key,trial_id=ident,role=role)
 for valid in [True,False]:
  candidate='c'+sha(key+':control:'+str(valid))[:10]
  packet.append(dict(candidate_id=candidate,task='Revise without changing meaning: The operator should inspect the logs only if the backup fails.',case_criteria='Keep recommendation, actor and necessary failure condition.',response='The operator should inspect the logs only if the backup fails.' if valid else 'Inspect the logs after every backup.'))
  mapping[candidate]=dict(reviewer=key,role='calibration',expected_gate='pass' if valid else 'fail')
 packet.sort(key=lambda c:sha('71207:'+c['candidate_id']));dump(folder/'packet.json',packet)
 request=instruction+json.dumps(packet,indent=2,ensure_ascii=False)+f'\nEND OF COMPLETE REVIEW PACKET {key}\n';(folder/'request.txt').write_text(request)
 message=f'Input-delivery preflight ONLY. Read exactly {folder}/request.txt with a first-line functions.exec pragma max_output_tokens:50000 and exec_command max_output_tokens:48000, displaying the entire request unchanged. Do NOT judge yet or read other files. Return only ACK grade{key} after its END marker. The parent audits complete packet display before permitting judgments. No delegation.'
 invocation=dict(task_name=f'/root/worker_grade_{key}',requested_model='gpt-6.1-sol',fork_turns='none',reasoning_effort='medium',message=message,request_sha256=sha(request));dump(folder/'invocation.json',invocation);inv.append(invocation);print(key,'bytes',len(request.encode()))
dump(G/'unblinding.json',mapping);dump(G/'registry.json',inv)
m=json.loads((P/'manifest.json').read_text());m['grading_frozen']={str((G/key/'request.txt').relative_to(P)):sha((G/key/'request.txt').read_text()) for key in ['1','2']};dump(P/'manifest.json',m)
