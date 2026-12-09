"""Recompute exact-bundle editorial comparisons from public recorded evidence."""
from collections import Counter
import hashlib,importlib.util,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def module(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
chunks=module('editorial_chunks',ROOT/'chunks.py')
common=module('editorial_scores',ROOT.parents[1]/'experiments/2026-12-05-coverage-and-artifacts/summarize.py')
diagnostics=module('editorial_diagnostics',ROOT/'diagnostics.py')
def read(p):return json.loads(p.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def normalize(s):return re.sub(r'\s+',' ',s.replace('`','')).strip()
def parse(s):return json.loads(s)
def validate_review(review,candidate):
 quality,effective=common.scores(review)
 available=[normalize(candidate['revision']),normalize(candidate['note'])]
 for group in ('gates','quality'):
  for field,item in review[group].items():
   assert any(normalize(item['evidence']) in s for s in available), f'unbound quote: {review["candidate_id"]} {group}.{field}: {item["evidence"]}'
 return quality,effective

def context(folder):
 trace=[json.loads(line) for line in (folder/'trace.jsonl').read_text().splitlines()]
 chunks.verify_delivery(folder/'chunks',read(folder/'chunks/index.json'),trace,read(folder/'ack.json'),folder.name)
 run=read(folder/'run.json');assert len(run['turns'])==2 and run['response_schema']=='pass'
 first,second=run['turns'];assert first['finished_at']<=second['started_at']
 assert first['duration_ms']<=300000 and second['duration_ms']<=600000
 assert all(e['timestamp']<second['started_at'] for e in trace), 'tool use in response turn'
 assert run['visible_tool_calls']==len(read(folder/'chunks/index.json')['chunks'])+1
 return dict(context=folder.name,**run)

def summarize(root=ROOT):
 manifest=read(root/'manifest.json')
 for name,expected in {**manifest['frozen'],**manifest['grading_frozen']}.items():assert digest(root/name)==expected,name
 if (root/'evidence-sha256.json').exists():
  for name,expected in read(root/'evidence-sha256.json').items():assert digest(root/name)==expected,name
 assert diagnostics.check()==read(root/'diagnostics.json')
 cases=read(root/'cases.json');registry=read(root/'unblinding.json');records={};usage=[]
 for folder in sorted((root/'generation').iterdir()):
  usage.append(context(folder));answers=read(folder/'responses.json');assert answers==parse((folder/'response.txt').read_text())
  assert len(answers)==8 and {a['id'] for a in answers}=={c['id'] for c in cases}
  for answer in answers:
   key=next(k for k,v in registry.items() if not v['control'] and v['generation']==folder.name and v['case']==answer['id'])
   records[key]={'candidate_id':key,'generation':folder.name,'case':answer['id'],'response_sha256':hashlib.sha256(json.dumps(answer,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'reviews':{}}
 calibration=[];primary={}
 for folder in sorted((root/'grading').iterdir()):
  usage.append(context(folder));packet={x['candidate_id']:x for x in read(folder/'packet.json')};reviews=read(folder/'reviews.json')
  assert reviews==parse((folder/'response.txt').read_text())
  assert len(reviews)==len(packet)==22 and {x['candidate_id'] for x in reviews}==set(packet)
  assignment=read(folder/'assignments.json')
  for review in reviews:
   key=review['candidate_id'];candidate=packet[key]
   if not registry[key]['control']:
    original=read(root/'generation'/registry[key]['generation']/'responses.json')
    assert candidate['answer']==next(a for a in original if a['id']==registry[key]['case'])
   quality,effective=validate_review(review,candidate['answer']);gate=common.gate(review)
   if registry[key]['control']:
    assert gate==registry[key]['expected_gate'], f'calibration failed: {folder.name} {key}'
    calibration.append({'reviewer':folder.name,'candidate_id':key,'gate':gate});continue
   records[key]['reviews'][folder.name]={'gates':{k:v['verdict'] for k,v in review['gates'].items()},'gate':gate,'quality':quality,'effective':effective}
   if key in assignment['primary']:assert key not in primary;primary[key]=folder.name
 assert len(primary)==len(records)==32
 for key,item in records.items():
  ratings=item['reviews'];p=ratings[primary[key]]
  item.update(primary_reviewer=primary[key],primary_quality=p['quality'],primary_gate=p['gate'],primary_effective=p['effective'])
  item['gate_disagreement']=any(r['gates']!=p['gates'] for r in ratings.values())
  item['quality_disagreement']=any(r['quality']!=p['quality'] for r in ratings.values())
  item['effective']=None if item['gate_disagreement'] else p['effective']
 pairs=[]
 for model in ('luna','terra'):
  for c in cases:
   old=next(x for x in records.values() if x['generation']==f'{model}-current' and x['case']==c['id']);new=next(x for x in records.values() if x['generation']==f'{model}-candidate' and x['case']==c['id'])
   delta=None if old['effective'] is None or new['effective'] is None else new['effective']-old['effective']
   pairs.append({'model':model,'case':c['id'],'current':old['candidate_id'],'candidate':new['candidate_id'],'delta':delta,'outcome':common.category(delta)})
 return {'records':list(records.values()),'calibration':calibration,'pairs':pairs,'pair_counts':dict(Counter(p['outcome'] for p in pairs)),'primary_gates':{condition:dict(Counter(x['primary_gate'] for x in records.values() if x['generation'].endswith(condition))) for condition in ('current','candidate')},'overlap':{'candidates':sum(len(v['reviews'])==2 for v in records.values()),'gate_disagreements':sum(v['gate_disagreement'] for v in records.values()),'quality_disagreements':sum(v['quality_disagreement'] for v in records.values())},'usage':usage}

if __name__=='__main__':
 result=summarize();assert {k:v for k,v in result.items() if k!='usage'}==read(ROOT/'results.json');assert result['usage']==read(ROOT/'usage.json')
 print(json.dumps({k:v for k,v in result.items() if k not in ('records','pairs','usage')},indent=2))
