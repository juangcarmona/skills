"""Post-dispatch coverage audit, kept separate from frozen-oracle results."""
from pathlib import Path
import importlib.util,json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('sandbox',ROOT/'check.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
case=next(c for c in json.loads((ROOT/'cases.json').read_text()) if c['id']=='clone-settings');oracle=ROOT/'supplemental/array-own-keys.js';result={}
for d in sorted((ROOT/'generation').iterdir()):
 f=d/'responses.json'
 if not f.exists():f=d/'extracted-responses.json'
 answer=next(a for a in json.loads(f.read_text()) if a['id']==case['id'])
 result[d.name]=m.check(case,answer['files'],oracle)
result['author-curated']=m.check(case,json.loads((ROOT/'controls/code.json').read_text())[case['id']],oracle)
result['corrected-reference']=m.check(case,{'settings.js':(ROOT/'supplemental/corrected-reference.js').read_text()},oracle)
assert result['corrected-reference']['status']=='pass'
print({k:v['status'] for k,v in result.items()})
