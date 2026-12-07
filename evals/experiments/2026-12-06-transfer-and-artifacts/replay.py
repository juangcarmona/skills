"""Replay this experiment's artifact or zero-inference native checks in temporary files."""
import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
ORIGINAL = '/srv/workspaces/skills-engineering/evals/runs/2026-12-06-transfer-and-artifacts'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind', choices=['artifacts', 'native'])
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='skills-replay-') as name:
        copy = Path(name) / 'experiment'
        shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns('__pycache__'))
        if args.kind == 'artifacts':
            spec = importlib.util.spec_from_file_location('artifact_replay', copy / 'artifacts.py')
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            rows = json.loads((copy / 'registry.json').read_text())
            result = {r['trial_id']: module.materialize(r['trial_id'], copy)
                      for r in rows if r['case_id'] == 'inventory-repository'}
            print(json.dumps(result, indent=2))
            return 0 if all(r['status'] == 'pass' for r in result.values()) else 1
        snapshot = Path(name) / 'frozen-skill'
        bundle = json.loads((copy / 'bundles.json').read_text())['write-for-llms:skill']
        for path, content in bundle['instructions'].items():
            target = snapshot / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
        for filename in ['native-probe.py', 'native-actual.py']:
            script = copy / filename
            source = script.read_text().replace(ORIGINAL, str(copy))
            source = source.replace('/srv/workspaces/skills-engineering/skills/write-for-llms', str(snapshot))
            script.write_text(source)
            subprocess.run([sys.executable, str(script)], check=True, timeout=160)
        result = json.loads((copy / 'native-loading/results.json').read_text())
        actual = json.loads((copy / 'native-loading/project-actual-write-for-llms.json').read_text())
        print(json.dumps(dict(runtime=result['runtime'], model_inferences=0,
                             synthetic=[dict(scenario=s['scenario'], status=s['status'],
                                             selected=s.get('expected_body_present'),
                                             other=s.get('other_body_present')) for s in result['scenarios']],
                             actual_entry=actual.get('complete_body_present')), indent=2))
        return 0 if actual.get('complete_body_present') and all(
            s.get('expected_body_present') and not s.get('other_body_present')
            for s in result['scenarios']) else 1


if __name__ == '__main__':
    sys.exit(main())
