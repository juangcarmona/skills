import json,shutil
from pathlib import Path
P=Path('/srv/workspaces/skills-engineering/evals/runs/2026-12-07-autonomous-worker')
def dump(f,v):f.write_text(json.dumps(v,indent=2)+'\n')
runs=[json.loads(f.read_text()) for f in (P/'grading').glob('*/run.json')]
for f in (P/'grading').glob('*/run.json'):
 r=json.loads(f.read_text());r['delivery']['model_reported_complete_view']=False;r['delivery']['raw_trace_contains_complete_request']=r['delivery']['complete_request_displayed'];r['delivery']['effective_display']='unconfirmed: reviewer reports middle truncation despite complete raw retained payload';dump(f,r)
 (f.parent/'response.txt').write_text(r['delivery']['preflight_ack']+'\n')
m=json.loads((P/'manifest.json').read_text());m.update(status='stopped',generation_status='completed',review_status='stopped-before-judgment',stopping_reason='Both reviewers report truncated effective input during preflight. Raw retained tool payload contains complete request; ingestion is not established by that fact. No permission to judge was issued. Schema-only reserve does not apply; no retry or score.',finished_at=max(t['finished_at'] for r in runs for t in r['turns']),actual_model_turns=18,reviewed_candidates=0);dump(P/'manifest.json',m)
for name in ['worker-capture.py','worker-snapshot.py','worker-grade-capture.py','worker-parent-receipts.py','worker-grading-prepare.py','stop-worker-review.py']:
 source=Path('/tmp')/name
 if source.exists():shutil.copyfile(source,P/'recording'/name)
