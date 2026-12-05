#!/usr/bin/env python3
"""Reproduce the observed prompt-exposure audit from retained public tool results."""
import json,collections
from pathlib import Path
p=Path(__file__).resolve().parent
rows=json.loads((p/'registry.json').read_text());out=[]
def strings(x):
 if isinstance(x,str):
  yield x
  try:y=json.loads(x)
  except (ValueError,TypeError):return
  if y!=x:yield from strings(y)
 elif isinstance(x,list):
  for y in x:yield from strings(y)
 elif isinstance(x,dict):
  for y in x.values():yield from strings(y)
for r in rows:
 f=p/'trials'/r['trial_id'];events=[e for e in map(json.loads,(f/'trace.jsonl').read_text().splitlines()) if e['type']=='tool_result'];texts=[s for e in events for s in strings(e['output'])];request=(f/'request.txt').read_text().strip();truncated=any('Warning: truncated output' in s or 'tokens truncated' in s for s in texts);full=any(request in s for s in texts)
 out.append({'trial_id':r['trial_id'],'model':r['requested_model'],'condition':r['condition'],'skill':r['skill'],'truncation_observed':truncated,'complete_request_in_single_tool_result':full,'response_whitespace_word_count': len((f/'response.txt').read_text().split()), 'exposure': 'complete request observed' if full else 'truncated without demonstrated recovery' if truncated else 'complete exposure unverified'})
(p/'loading-audit.json').write_text(json.dumps({'method':'Inspect retained public tool results for the complete exact request and truncation markers. A complete displayed request does not prove attention; absence of a full single result does not prove missing coverage when chunked reads occur. No retries or result exclusions.','trials':out,'counts':dict(collections.Counter(r['exposure'] for r in out))},indent=2)+'\n')
print(dict(collections.Counter((r['model'],r['exposure']) for r in out)))
