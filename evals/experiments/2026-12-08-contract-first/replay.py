"""Audit frozen inputs, actual delivery, response/check bindings and blind scores."""
import collections, hashlib, importlib.util, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def module(name,path):
 spec=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
chunks=module('contract_chunks',ROOT/'chunks.py')
common=module('contract_scores',ROOT.parents[1]/'experiments/2026-12-05-coverage-and-artifacts/summarize.py')
def read(p):return json.loads(p.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def normalize(s):return re.sub(r'\s+',' ',s.replace('`','')).strip()
def leaves(v):
 if isinstance(v,str):yield v
 elif isinstance(v,dict):
  for k,x in v.items():yield k;yield from leaves(x)
 elif isinstance(v,list):
  for x in v:yield from leaves(x)
def parse(raw):
 raw=raw.strip()
 if raw.startswith('```'):raw=raw.split('\n',1)[1].rsplit('```',1)[0]
 return json.loads(raw)
def validate_review(review,candidate):
 quality,effective=common.scores(review)
 available=[normalize(s) for s in leaves(candidate['answer'])]+[normalize(s) for s in leaves(candidate.get('checks'))]
 if candidate.get('format_note'):
  available.append(normalize(json.dumps(candidate['format_note'],ensure_ascii=False)))
 for group in ('gates','quality'):
  for key,item in review[group].items():
   quote=normalize(item['evidence'])
   assert any(quote in s for s in available), f'unbound quote: {review["candidate_id"]} {group}.{key}: {quote}'
 return quality,effective

def audit_context(folder):
 trace=[json.loads(line) for line in (folder/'trace.jsonl').read_text().splitlines()]
 chunks.verify_delivery(folder/'chunks',read(folder/'chunks/index.json'),trace,read(folder/'ack.json'),folder.name)
 run=read(folder/'run.json');assert len(run['turns'])==2 and run['delivery']['model_confirmed_complete']
 assert run['turns'][0]['finished_at']<=run['turns'][1]['started_at']
 assert all(t['duration_ms']<=900000 for t in run['turns'])
 # No tools are allowed after receipt. The response turn is intentionally tool-free.
 assert all(t['timestamp']<run['turns'][1]['started_at'] for t in trace), folder
 assert run['visible_tool_calls']==len(read(folder/'chunks/index.json')['chunks'])+1
 return run

def summarize(root=ROOT):
 manifest=read(root/'manifest.json')
 retained=read(root/'retained-paths.json')['paths']
 for name,expected in {**manifest['frozen'],**manifest['grading_frozen']}.items():assert digest(root/retained.get(name,name))==expected, name
 if (root/'evidence-sha256.json').exists():
  for name,expected in read(root/'evidence-sha256.json').items():assert digest(root/name)==expected,name
 cases=read(root/'cases.json');registry=read(root/'unblinding.json');records={};usage=[]
 for folder in sorted((root/'generation').iterdir()):
  run=audit_context(folder);usage.append(dict(context=folder.name,**run))
  raw=(folder/'response.txt').read_text()
  if run['response_schema']=='pass':answers=parse(raw);assert answers==read(folder/'responses.json')
  else:
   answers,end=json.JSONDecoder().raw_decode(raw.strip());assert raw.strip()[end:]=='}'
   assert answers==read(folder/'extracted-responses.json')
   assert read(folder/'extraction.json')['strict_json']=='fail'
  assert len(answers)==6 and {x['id'] for x in answers}=={x['id'] for x in cases}
  checks=read(folder/'checks.json')
  for answer in answers:
   check=checks.get(answer['id'])
   if check:
    assert check['source_sha256']=={p:hashlib.sha256(s.encode()).hexdigest() for p,s in answer['files'].items()}
    oracle=root/'oracles'/f"{answer['id']}{'.js' if answer['id']=='clone-settings' else '.py'}"
    assert check['oracle_sha256']==digest(oracle)
   key=next(k for k,v in registry.items() if not v['control'] and v['generation']==folder.name and v['case']==answer['id'])
   records[key]={'candidate_id':key,'generation':folder.name,'case':answer['id'],'kind':next(c['kind'] for c in cases if c['id']==answer['id']),'checks':check,'batch_format':run['response_schema'],'reviews':{}}
 calibration=[];primary={}
 for folder in sorted((root/'grading').iterdir()):
  run=audit_context(folder);usage.append(dict(context=folder.name,**run))
  packet={x['candidate_id']:x for x in read(folder/'packet.json')};reviews=read(folder/'reviews.json')
  assert parse((folder/'response.txt').read_text())==reviews
  assert len(reviews)==len(packet)==26 and {x['candidate_id'] for x in reviews}==set(packet)
  assignment=read(folder/'assignments.json')
  for review in reviews:
   key=review['candidate_id'];candidate=packet[key]
   if not registry[key]['control']:
    source=root/'generation'/registry[key]['generation'];f=source/'responses.json'
    if not f.exists():f=source/'extracted-responses.json'
    assert candidate['answer']==next(x for x in read(f) if x['id']==registry[key]['case'])
    assert candidate['checks']==read(source/'checks.json').get(registry[key]['case'])
   quality,effective=validate_review(review,candidate)
   gate=common.gate(review)
   if registry[key]['control']:
    assert gate==registry[key]['expected_gate'], f'calibration failed: {folder.name} {key}'
    calibration.append({'reviewer':folder.name,'candidate_id':key,'gate':gate});continue
   records[key]['reviews'][folder.name]={'gates':{k:v['verdict'] for k,v in review['gates'].items()},'gate':gate,'quality':quality,'effective':effective}
   if key in assignment['primary']:assert key not in primary;primary[key]=folder.name
 assert len(primary)==len(records)==36
 for key,item in records.items():
  ratings=item['reviews'];p=ratings[primary[key]];item.update(primary_reviewer=primary[key],primary_quality=p['quality'],primary_gate=p['gate'],primary_effective=p['effective'])
  item['gate_disagreement']=any(r['gates']!=p['gates'] for r in ratings.values())
  item['quality_disagreement']=any(r['quality']!=p['quality'] for r in ratings.values())
  item['effective']=None if item['gate_disagreement'] else p['effective']
  if item['checks'] and item['checks']['status']!='pass':item['effective']=0
 supplemental=read(root/'supplemental/results.json')
 assert supplemental['oracle_sha256']==digest(root/'supplemental/array-own-keys.js')
 for name,check in supplemental['checks'].items():
  if name=='author-curated':files=read(root/'controls/code.json')['clone-settings']
  elif name=='corrected-reference':files={'settings.js':(root/'supplemental/corrected-reference.js').read_text()}
  else:
   folder=root/'generation'/name;f=folder/'responses.json'
   if not f.exists():f=folder/'extracted-responses.json'
   files=next(x['files'] for x in read(f) if x['id']=='clone-settings')
  assert check['source_sha256']=={p:hashlib.sha256(s.encode()).hexdigest() for p,s in files.items()}
  assert check['oracle_sha256']==supplemental['oracle_sha256']
 pairs={}
 for other in ('current','ponytail'):
  pairs[other]=[]
  for model in ('luna','terra'):
   for case in cases:
    a=next(x for x in records.values() if x['generation']==f'{model}-{other}' and x['case']==case['id'])
    b=next(x for x in records.values() if x['generation']==f'{model}-candidate' and x['case']==case['id'])
    delta=None if a['effective'] is None or b['effective'] is None else b['effective']-a['effective']
    pairs[other].append({'model':model,'case':case['id'],'comparison':a['candidate_id'],'candidate':b['candidate_id'],'delta':delta,'outcome':common.category(delta)})
 return {'supplemental_array_checks':{k:v['status'] for k,v in supplemental['checks'].items()},'records':list(records.values()),'calibration':calibration,'pairs':pairs,'pair_counts':{k:dict(collections.Counter(p['outcome'] for p in v)) for k,v in pairs.items()},'overlap':{'candidates':sum(len(v['reviews'])==2 for v in records.values()),'gate_disagreements':sum(v['gate_disagreement'] for v in records.values()),'quality_disagreements':sum(v['quality_disagreement'] for v in records.values())},'code_checks':dict(collections.Counter(v['checks']['status'] for v in records.values() if v['checks'])),'usage':usage}

if __name__=='__main__':
 result=summarize()
 assert {k:v for k,v in result.items() if k!='usage'}==read(ROOT/'results.json')
 assert result['usage']==read(ROOT/'usage.json')
 print(json.dumps({k:v for k,v in result.items() if k not in ('records','pairs','usage')},indent=2))
