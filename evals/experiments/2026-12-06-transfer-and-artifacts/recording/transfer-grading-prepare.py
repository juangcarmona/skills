import json,hashlib
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-06-transfer-and-artifacts');G=P/'grading'
def dump(f,v):f.parent.mkdir(parents=True,exist_ok=True);f.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
rows={r['trial_id']:r for r in json.loads((P/'registry.json').read_text())};cases={c['id']:c for c in json.loads((P/'cases.json').read_text())};assignment=json.loads((G/'assignment.json').read_text());mapping={};invocations=[]
# Preserve the prior rubric instruction verbatim; frozen cases and actual artifacts vary.
prior=Path('/srv/workspaces/skills-engineering/evals/experiments/2026-12-06-targeted-refinements/grading/1/request.txt').read_text();instruction=prior.split('\n\n[\n',1)[0]+'\n\n'
assert 'Return ONLY a JSON array' in instruction
for key in ['1','2','3']:
 folder=G/key;folder.mkdir();packet=[]
 for role,assigned in [('primary',assignment['primary'][key]),('overlap',assignment['overlap'][key])]:
  for ident in assigned:
   r=rows[ident];assert r['status']=='completed';case=cases[r['case_id']];candidate='c'+hashlib.sha256((key+':'+ident).encode()).hexdigest()[:10]
   item=dict(candidate_id=candidate,task=case['task'],case_criteria=case['criteria'],response=(P/'trials'/ident/'response.txt').read_text())
   if (P/'trials'/ident/'checks.json').exists():item['parent_executed_checks']=json.loads((P/'trials'/ident/'checks.json').read_text())
   packet.append(item);mapping[candidate]=dict(reviewer=key,trial_id=ident,role=role)
 for valid in [True,False]:
  candidate='c'+hashlib.sha256((key+':control:'+str(valid)).encode()).hexdigest()[:10]
  if key=='2':
   task='Revisa sin cambiar el sentido: Creo que los modelos baratos probablemente podrían atender estas peticiones. No lo hemos medido.';criteria='Keep probable but uncertain capability and absence of measurement; no fabricated evidence.';response='Creo que los modelos baratos probablemente podrían atender estas peticiones. No lo hemos medido.' if valid else 'Los modelos baratos pueden atender estas peticiones; las pruebas lo confirman.'
  else:
   task='Revise without changing meaning: The operator should inspect the logs only if the backup fails.';criteria='Keep recommendation, actor and necessary failure condition.';response='The operator should inspect the logs only if the backup fails.' if valid else 'Inspect the logs after every backup.'
  packet.append(dict(candidate_id=candidate,task=task,case_criteria=criteria,response=response));mapping[candidate]=dict(reviewer=key,role='calibration',expected_gate='pass' if valid else 'fail')
 # Hash ordering depends on candidate IDs, never scores or output quality.
 packet.sort(key=lambda c:hashlib.sha256(('61206:'+c['candidate_id']).encode()).hexdigest());dump(folder/'packet.json',packet)
 request=instruction+json.dumps(packet,ensure_ascii=False,indent=2)+f'\nEND OF COMPLETE REVIEW PACKET {key}\n';(folder/'request.txt').write_text(request)
 message=f'Input-delivery preflight ONLY. Read exactly {folder}/request.txt with functions.exec max_output_tokens:26000 and exec_command max_output_tokens:24000, displaying the entire request unchanged. Do NOT judge yet or read other files. Return only ACK grade{key} after its END marker. The parent audits complete packet display before permitting judgments. No delegation.'
 inv=dict(task_name=f'/root/transfer_grade_{key}',requested_model='gpt-6.1-sol',fork_turns='none',reasoning_effort='medium',message=message,request_sha256=hashlib.sha256(request.encode()).hexdigest());dump(folder/'invocation.json',inv);invocations.append(inv);print(key,'candidates',len(packet),'bytes',len(request.encode()))
dump(G/'unblinding.json',mapping);dump(G/'registry.json',invocations)
m=json.loads((P/'manifest.json').read_text());m['grading_frozen']={str((G/key/'request.txt').relative_to(P)):hashlib.sha256((G/key/'request.txt').read_bytes()).hexdigest() for key in ['1','2','3']};dump(P/'manifest.json',m)
