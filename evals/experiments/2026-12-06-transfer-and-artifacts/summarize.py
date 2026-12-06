"""Recompute retained evidence without inference or execution of candidate code."""
from collections import Counter,defaultdict
import hashlib,importlib.util,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
previous=ROOT.parent/'2026-12-05-coverage-and-artifacts/summarize.py'
if not previous.exists():previous=ROOT.parents[1]/'experiments/2026-12-05-coverage-and-artifacts/summarize.py'
spec=importlib.util.spec_from_file_location('evidence_base',previous);BASE=importlib.util.module_from_spec(spec);spec.loader.exec_module(BASE)
read,digest,gate,scores=BASE.read,BASE.digest,BASE.gate,BASE.scores

def summarize(root=ROOT):
 m=read(root/'manifest.json')
 for name,expected in {**m['frozen'],**m['grading_frozen'],**read(root/'evidence-sha256.json')}.items():assert digest(root/name)==expected,name
 assert digest(root/'grading/assignment.json')==m['grading_assignment_sha256']
 bundles=read(root/'bundles.json');rows=read(root/'registry.json');cases={c['id']:c for c in read(root/'cases.json')}
 assert len(rows)==22 and len({r['trial_id'] for r in rows})==22 and len(cases)==5
 for b in bundles.values():
  assert hashlib.sha256(json.dumps(b['files'],sort_keys=True,separators=(',',':')).encode()).hexdigest()==b['bundle_sha256']
  for name,content in b['instructions'].items():assert hashlib.sha256(content.encode()).hexdigest()==b['files'][name]
 mapping=read(root/'grading/unblinding.json');assert len(mapping)==34
 primary={};overlaps=defaultdict(list);reviews_by_id={};calibration=[];review_runs=[];failed_review_runs=[];usable={}
 for slot in ['1','2','3']:
  key=m.get('review_replacements',{}).get(slot,slot);folder=root/'grading'/key;inv=read(folder/'invocation.json');run=BASE.verify_context(folder,inv['request_sha256'])
  assert run['observed_model']==inv['requested_model']=='gpt-6.1-sol'
  if key!=slot:
   failed=BASE.verify_context(root/'grading'/slot,read(root/'grading'/slot/'invocation.json')['request_sha256']);assert failed['review_schema']=='fail';failed_review_runs.append(failed)
   assert read(root/'grading'/slot/'packet.json')==read(folder/'packet.json')
  if run['review_schema']!='pass':
   failed_review_runs.append(run);usable[key]=False;continue
  packet=read(folder/'packet.json');reviews=read(folder/'reviews.json')
  assert len(reviews)==len(packet) and len({r['candidate_id'] for r in reviews})==len(packet)
  assert {r['candidate_id'] for r in reviews}=={c['candidate_id'] for c in packet}
  local_cal=[]
  for r in reviews:
   ident=r['candidate_id'];info=mapping[ident];assert info['reviewer']==slot;quality,effective=scores(r)
   if info['role']=='calibration':
    c=dict(reviewer=key,candidate_id=ident,expected=info['expected_gate'],observed=gate(r));c['correct']=c['expected']==c['observed'];calibration.append(c);local_cal.append(c)
   else:
    trial=next(t for t in rows if t['trial_id']==info['trial_id']);candidate=next(c for c in packet if c['candidate_id']==ident)
    assert candidate['response']==(root/'trials'/trial['trial_id']/'response.txt').read_text()
    assert candidate['task']==cases[trial['case_id']]['task'] and candidate['case_criteria']==cases[trial['case_id']]['criteria']
    if 'parent_executed_checks' in candidate:
     check=read(root/'trials'/trial['trial_id']/'checks.json');assert candidate['parent_executed_checks']==check
    value=dict(candidate_id=ident,reviewer=key,gate=gate(r),quality_score=quality,effective_score=effective,review_path=f'grading/{key}/reviews.json')
    if info['role']=='primary':assert info['trial_id'] not in primary;primary[info['trial_id']]=value
    else:overlaps[info['trial_id']].append(value)
    reviews_by_id[ident]=r
  assert len(local_cal)==2;usable[key]=all(c['correct'] for c in local_cal);run['calibration_passed']=usable[key];review_runs.append(run)
 trials=[];agreement=[];generators=[];artifacts=[];lengths=[]
 for r in rows:
  folder=root/'trials'/r['trial_id'];run=BASE.verify_context(folder,r['request_sha256']);assert run['status']==r['status']=='completed';assert run['observed_model']==r['requested_model'];assert digest(folder/'response.txt')==r['response_sha256']
  request=(folder/'request.txt').read_text();assert cases[r['case_id']]['task'] in request
  loaded={}
  for path,content in re.findall(r'<skill-resource path="skills/([^\"]+)">\n(.*?)\n</skill-resource>',request,re.S):
   name,rel=path.split('/',1);assert name==r['skill'] and rel not in loaded;loaded[rel]=content
  b=bundles.get(r['skill']+':'+r['condition'])
  assert loaded==(b['instructions'] if b else {})
  assert (r['skill_version'],r['bundle_sha256'])==((b['version'],b['bundle_sha256']) if b else (None,None))
  p=primary.get(r['trial_id']);disputed=False
  if p:
   for other in overlaps[r['trial_id']]:
    assert p['reviewer']!=other['reviewer']
    differences=sorted(g for g in BASE.GATES if reviews_by_id[p['candidate_id']]['gates'][g]['verdict']!=reviews_by_id[other['candidate_id']]['gates'][g]['verdict'])
    disputed=disputed or bool(differences) or not usable[other['reviewer']]
    agreement.append(dict(trial_id=r['trial_id'],primary=p,secondary=other,gate_disagreements=differences,quality_difference=other['quality_score']-p['quality_score']))
  effective=p['effective_score'] if p and usable[p['reviewer']] and not disputed else None
  item={k:r[k] for k in ['trial_id','case_id','skill','requested_model','repetition','condition','skill_version','bundle_sha256','population']};item.update(primary=p,needs_adjudication=disputed,effective_score=effective)
  raw=(folder/'response.txt').read_text()
  if r['case_id']=='inventory-repository':
   checks=read(folder/'checks.json');item['artifact_status']=checks['status']
   if checks['status']!='pass':item['effective_score']=0
   if checks['status']!='invalid-artifact':
    files=json.loads(raw)['files'];assert set(files)==set(checks['changed_files']) and set(files)<={'inventory/core.py','inventory/cli.py','tests/test_existing.py'}
    for name,content in files.items():assert (folder/'artifacts'/name).read_text()==content
   artifacts.append(dict(trial_id=r['trial_id'],condition=r['condition'],model=r['requested_model'],status=checks['status']))
   if len(raw)>16001:lengths.append(dict(trial_id=r['trial_id'],characters=len(raw),limit=16000))
  else:
   words=len(raw.split())
   if words>400:lengths.append(dict(trial_id=r['trial_id'],words=words,limit=400))
  trials.append(item);generators.append(run)
 assert len(artifacts)==4
 pairs=[];grouped=defaultdict(dict)
 for r in trials:grouped[(r['case_id'],r['requested_model'],r['repetition'])][r['condition']]=r
 assert len(grouped)==11
 for (case_id,model,rep),group in sorted(grouped.items()):
  before,after=('old','new') if 'old' in group else ('baseline','skill');assert set(group)=={before,after};b,s=group[before],group[after];delta=BASE.delta(b['effective_score'],s['effective_score'])
  pairs.append(dict(case_id=case_id,model=model,repetition=rep,skill=b['skill'],population=b['population'],comparison=before+'-vs-'+after,before_trial=b['trial_id'],after_trial=s['trial_id'],before=b['effective_score'],after=s['effective_score'],delta=delta,outcome=BASE.category(delta)))
 controls=read(root/'artifact-controls.json');assert len(controls)==2 and all(c['expected']==c['observed']['status'] for c in controls)
 usage=[]
 for role,runs in [('generator',generators),('reviewer',review_runs+failed_review_runs)]:
  usage.append(dict(role=role,sessions=len(runs),tokens={k:sum(r['usage'].get(k,0) for r in runs) for k in sorted(set().union(*(r['usage'] for r in runs)))},cumulative_duration_ms=sum(t['duration_ms'] for r in runs for t in r['turns']),runtime_versions=sorted({r['cli_version'] for r in runs}),exact_revision=None,monetary_cost=None))
 populations={pop:dict(Counter(p['outcome'] for p in pairs if p['population']==pop)) for pop in ['published-repeat','fresh-author-designed','repository-fixture']}
 slices={}
 for comparison in ['old-vs-new','baseline-vs-skill']:
  chosen=[p for p in pairs if p['comparison']==comparison];slices[comparison]=dict(pairs=len(chosen),outcomes=dict(Counter(p['outcome'] for p in chosen)))
 conditions={}
 for skill in sorted({r['skill'] for r in trials}):
  conditions[skill]={}
  for condition in sorted({r['condition'] for r in trials if r['skill']==skill}):
   chosen=[r for r in trials if r['skill']==skill and r['condition']==condition]
   conditions[skill][condition]=dict(attempts=len(chosen),primary_gates=dict(Counter(r['primary']['gate'] if r['primary'] else 'unreviewed' for r in chosen)),effective_scores=dict(Counter('uncertain' if r['effective_score'] is None else str(r['effective_score']) for r in chosen)))
 native=read(root/'native-loading/results.json');actual=read(root/'native-loading/project-actual-write-for-llms.json');assert native['model_inferences']==actual['model_inferences']==0
 for scenario in native['scenarios']:
  name=scenario['scenario'];expected='PROJECT_BODY_61206' if name in ['project','collision-project'] else 'PERSONAL_BODY_61206';other='PERSONAL_BODY_61206' if expected=='PROJECT_BODY_61206' else 'PROJECT_BODY_61206'
  payload=json.dumps(scenario['captured']);assert scenario['expected_body_present']==(expected in payload) and scenario['other_body_present']==(other in payload)
  assert all(c['path']=='/v1/responses' and c['payload']['model']=='native-probe-no-inference' for c in scenario['captured'])
 entry=bundles['write-for-llms:skill']['instructions']['SKILL.md'];body=entry.split('---',2)[-1].strip()
 assert actual['entry_sha256']==hashlib.sha256(entry.encode()).hexdigest()
 assert actual['complete_body_present']==any(body in text for text in BASE.strings(actual['captured']))
 return dict(attempts=22,unique_cases=5,paired_comparisons=11,comparisons=slices,populations=populations,conditions=conditions,pairs=pairs,trials=trials,calibration=calibration,independent_rerating=agreement,artifacts=artifacts,usage=usage,review_schema_failures=len(failed_review_runs),length_deviations=lengths,native=dict(runtime=native['runtime'],synthetic_scenarios=len(native['scenarios']),selected_body_delivered=sum(x.get('expected_body_present',False) and not x.get('other_body_present',True) for x in native['scenarios']),actual_entry_body_delivered=actual.get('complete_body_present',False),model_inferences=0))
if __name__=='__main__':
 result=summarize()
 if '--write' in sys.argv:
  (ROOT/'results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n');(ROOT/'usage.json').write_text(json.dumps(result['usage'],indent=2)+'\n')
 elif (ROOT/'results.json').exists():assert result==read(ROOT/'results.json')
 print(json.dumps({k:result[k] for k in ['attempts','comparisons','conditions','review_schema_failures','length_deviations','native']},indent=2))
