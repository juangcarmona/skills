"""Replay public synthetic artifacts in the frozen networkless test wrapper."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('worker_sandbox', ROOT / 'check_workspace.py')
sandbox = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sandbox)


def replay(root=ROOT):
    records = {}
    for trial in sorted((root / 'trials').glob('t*')):
        workspace = trial / 'artifacts'
        records[trial.name] = {'public': sandbox.check(workspace), 'oracle': sandbox.check(workspace, root / 'oracle.py')}
    return records


if __name__ == '__main__':
    records = replay()
    print(json.dumps(records, indent=2))
    raise SystemExit(0 if all(r[k]['status'] == 'pass' for r in records.values() for k in ['public','oracle']) else 1)
