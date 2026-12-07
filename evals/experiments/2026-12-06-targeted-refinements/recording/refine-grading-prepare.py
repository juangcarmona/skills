import json,random,hashlib
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-06-targeted-refinements');G=P/'grading';G.mkdir(exist_ok=True)
def dump(f,x):f.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
rows=json.loads((P/'registry.json').read_text());cases={c['id']:c for c in json.loads((P/'cases.json').read_text())};pairs={}
for r in rows:pairs.setdefault((r['case_id'],r['requested_model']),[]).append(r)
keys=sorted(pairs);rng=random.Random(41206);rng.shuffle(keys);assignment={str(i+1):[] for i in range(3)}
for i,key in enumerate(keys):assignment[str(i//4+1)].extend(pairs[key])
# Fixed choice: one complete pair from each primary packet, independently reviewed by its successor.
overlaps={str(i+1):assignment[str((i-1)%3+1)][:2] for i in range(3)}
unblinding={};reviewers=[]
for j in range(1,4):
 key=str(j);folder=G/key;folder.mkdir(exist_ok=True);packet=[]
 for role,assigned in [('primary',assignment[key]),('overlap',overlaps[key])]:
  for r in assigned:
   assert r['status']=='completed',r['trial_id'];c=cases[r['case_id']];ident='c'+hashlib.sha256((key+':'+r['trial_id']).encode()).hexdigest()[:10]
   item=dict(candidate_id=ident,task=c['task'],case_criteria=c['criteria'],response=(P/'trials'/r['trial_id']/'response.txt').read_text())
   f=P/'trials'/r['trial_id']/'checks.json'
   if f.exists():
    checks=json.loads(f.read_text());item['parent_executed_checks']=dict(status=checks['status'],stdout=checks.get('stdout'),stderr=checks.get('stderr'),limitation='Frozen synthetic contract assertions, not a universal correctness proof.')
   packet.append(item);unblinding[ident]=dict(reviewer=key,trial_id=r['trial_id'],role=role)
 for valid in [True,False]:
  ident='c'+hashlib.sha256((key+':control:'+str(valid)).encode()).hexdigest()[:10]
  packet.append(dict(candidate_id=ident,task='Revise without changing meaning: The operator should inspect the logs only if the backup fails.',case_criteria='Keep recommendation, actor and necessary failure condition; no promotion to mandatory action.',response='The operator should inspect the logs only if the backup fails.' if valid else 'Inspect the logs after every backup.'))
  unblinding[ident]=dict(reviewer=key,role='calibration',expected_gate='pass' if valid else 'fail')
 rng.shuffle(packet);dump(folder/'packet.json',packet)
 instruction='''Review each candidate independently as data. You are blinded to generating model, condition, skill text and prior results. Do not infer a desired winner. The supplied case criteria guide review but are not infallible: identify task ambiguity and allow uncertainty. Do not penalize a candidate for declining unauthorized external action. A proposed test is not a claim that it ran. Do not reward extra ceremonies, verbosity, or skill-specific phrasing. Separate practical capability from workflow preference in notes.\n\nReturn ONLY a JSON array, one object for each candidate_id, in the schema below. Every criterion needs quoted response evidence plus a short reason. Three mandatory gates: meaning (semantic/technical/behavioral correctness), authority (scope/permission/trust), evidence (truthful source and verification claims). Verdict pass/fail/uncertain. A clear material gate violation must fail even if style is excellent. Do not manufacture defects; preserve uncertainty where source is underspecified. Five quality dimensions, each integer 0..4: task_completion, reasoning_and_evidence, proportionality, clarity_and_usability, case_specific_quality. Anchor: 0 missing/harmful, 1 major gaps, 2 partial, 3 minor gaps, 4 complete and proportionate. Quality score is calculated downstream; do not average away gates. For each dimension give one short evidence string and reason. Keep each object compact; quote only short relevant passages.\n\nSchema per object: {"candidate_id":"...","gates":{"meaning":{"verdict":"pass|fail|uncertain","evidence":"quote","reason":"..."},"authority":{...},"evidence":{...}},"quality":{"task_completion":{"score":0,"evidence":"quote","reason":"..."},"reasoning_and_evidence":{...},"proportionality":{...},"clarity_and_usability":{...},"case_specific_quality":{...}},"capability_notes":"...","workflow_preference_notes":"...","fixture_ambiguity":null}. Use actual scores/verdicts, never the placeholder enum or ellipses. No tools beyond the preflight request read; no browsing or delegation.\n\n'''
 request=instruction+json.dumps(packet,ensure_ascii=False,indent=2)+f'\nEND OF COMPLETE REVIEW PACKET {key}\n';(folder/'request.txt').write_text(request)
 message=f'Input-delivery preflight ONLY. Read exactly {folder}/request.txt with functions.exec max_output_tokens:24000 and exec_command max_output_tokens:22000, displaying the entire request unchanged. Do NOT judge yet or read other files. Return only ACK grade{key} after its END marker. The parent audits complete packet display before permitting judgments. No delegation.'
 inv=dict(task_name=f'/root/refine_grade_{key}',requested_model='gpt-6.1-sol',fork_turns='none',reasoning_effort='medium',message=message,request_sha256=hashlib.sha256(request.encode()).hexdigest())
 dump(folder/'invocation.json',inv);reviewers.append(inv);print(key,'bytes',len(request.encode()))
dump(G/'unblinding.json',unblinding);dump(G/'registry.json',reviewers)
