"""Advisory literal retention checks; never infer semantic fidelity or writing quality."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def literals(text):
 return {'numbers':sorted(set(re.findall(r'\b\d+(?:\.\d+)?%?',text))), 'links':re.findall(r'\[[^\]]+\]\(([^)]+)\)',text), 'inline_code':re.findall(r'`([^`]+)`',text)}

def check():
 cases={c['id']:c for c in json.loads((ROOT/'cases.json').read_text())};rows=[]
 for folder in sorted((ROOT/'generation').iterdir()):
  for response in json.loads((folder/'responses.json').read_text()):
   source=literals(cases[response['id']]['source']);candidate=literals(response['revision'])
   rows.append({'context':folder.name,'case':response['id'],'source':source,'revision':candidate,'literal_match':source==candidate,'semantic_verdict':None})
 return {'kind':'advisory-literal-check','semantic_detection':False,'rows':rows}

if __name__=='__main__':
 result=check()
 print(json.dumps({'literal_match':sum(r['literal_match'] for r in result['rows']),'responses':len(result['rows']),'semantic_detection':False}))
