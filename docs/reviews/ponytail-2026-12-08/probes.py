"""Offline audit probes; extract reviewed pure functions, never run plugins or inference."""
import ast,contextlib,io,json,re,tempfile,zlib
from pathlib import Path
ROOT=Path('/reference')

def selected(path,names,namespace):
 tree=ast.parse(path.read_text());body=[]
 for node in tree.body:
  if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.name in names:body.append(node)
  elif isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id in names for t in node.targets):body.append(node)
 assert len(body)==len(names),(names,len(body))
 exec(compile(ast.Module(body=body,type_ignores=[]),str(path),'exec'),namespace)
 return namespace

ns=selected(ROOT/'benchmarks/agentic/run.py',{'CODE_EXT','_SELFCHECK_DEFS','_is_test','_count','_selfcheck_split','gz','code_stats'},dict(Path=Path,re=re,zlib=zlib))
results=[]
with tempfile.TemporaryDirectory() as name:
 root=Path(name);(root/'main.py').write_text('from _policy import validate\nvalidate(1)\n');(root/'_policy.py').write_text('def validate(value):\n    if value < 0:\n        raise ValueError(value)\n    return value\n');observed=ns['code_stats'](root)
 results.append(dict(id='private-source-omitted',source_files_present=2,observed=observed,reproduced=observed['src_files']==1))
with tempfile.TemporaryDirectory() as name:
 root=Path(name);(root/'widget.ts').write_text('export const total = 1;\n');(root/'widget.test.ts').write_text('expect(total).toBe(1);\n');observed=ns['code_stats'](root)
 results.append(dict(id='typescript-test-counted-as-source',expected_test_files=1,observed=observed,reproduced=observed['test_files']==0 and observed['src_files']==2))
ns=selected(ROOT/'benchmarks/agentic/judge.py',{'parse_score'},dict(re=re,json=json));selected(ROOT/'benchmarks/agentic/complete.py',{'SCORE_KEY','parse_complete','_rank_ok'},ns)
score=ns['parse_score']('{"over_engineering":99}');complete=ns['parse_complete']('{"completeness":99}')
with contextlib.redirect_stdout(io.StringIO()):accepted=ns['_rank_ok']({('case','complete'):{'completeness':99},('case','stub'):{'completeness':-1}})
results.append(dict(id='out-of-range-judge-scores',observed_overengineering=score,observed_completeness=complete,rank_gate_accepts=accepted,reproduced=score['over_engineering']==99 and complete['completeness']==99 and accepted))
text=(ROOT/'examples/email-validation.md').read_text();body=text.split('## With Ponytail',1)[1];code=re.search(r'```python\n(.*?)```',body,re.S).group(1);local={};exec(compile(ast.parse(code),'<published-email-example>','exec'),local)
inputs=['normal@example.com','name with spaces@example.com','ok@example.com\r\nX-Injected: yes'];out={v:local['is_valid_email'](v) for v in inputs}
results.append(dict(id='published-email-example-accepts-injection',observed=out,reproduced=all(out.values())))
print(json.dumps(results,indent=2));assert all(r['reproduced'] for r in results)
