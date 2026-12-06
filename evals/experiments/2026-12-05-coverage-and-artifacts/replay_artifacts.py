"""Replay public contract assertions without overwriting original receipts (Linux/bwrap)."""
import argparse
import json
from pathlib import Path
import resource
import shutil
import subprocess
import tempfile


def limits():
    resource.setrlimit(resource.RLIMIT_CPU, (3, 3))
    resource.setrlimit(resource.RLIMIT_AS, (256 * 1024**2, 256 * 1024**2))
    resource.setrlimit(resource.RLIMIT_FSIZE, (1024**2, 1024**2))
    resource.setrlimit(resource.RLIMIT_NOFILE, (64, 64))


def replay(source, contract):
    with tempfile.TemporaryDirectory(prefix='skill-contract-') as name:
        folder = Path(name)
        for filename in ['candidate.py', 'oracle.py']:
            shutil.copyfile(source / filename, folder / filename)
        command = ['bwrap', '--unshare-user', '--unshare-pid', '--unshare-net', '--unshare-ipc', '--die-with-parent', '--new-session', '--clearenv', '--cap-drop', 'ALL', '--ro-bind', '/usr', '/usr', '--ro-bind', '/lib', '/lib', '--ro-bind', '/lib64', '/lib64', '--ro-bind', str(folder), '/work', '--proc', '/proc', '--dev', '/dev', '--tmpfs', '/tmp', '--chdir', '/work', '/usr/bin/python3', '-I', '/work/oracle.py', contract]
        try:
            completed = subprocess.run(command, capture_output=True, text=True, timeout=8, preexec_fn=limits)
            return dict(status='pass' if completed.returncode == 0 else 'fail', exit_code=completed.returncode, stdout=completed.stdout, stderr=completed.stderr)
        except subprocess.TimeoutExpired:
            return dict(status='timeout')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    root = Path(__file__).resolve().parent
    records = []
    for control in json.loads((root / 'artifact-controls/results.json').read_text()):
        name = f'{control["kind"]}-{control["quality"]}'
        result = replay(root / 'artifact-controls' / name, control['kind'])
        records.append(dict(id=name, expected=control['expected'], **result))
    cases = {c['id']: c for c in json.loads((root / 'cases.json').read_text())}
    for original in json.loads((root / 'artifact-results.json').read_text()):
        result = replay(root / 'trials' / original['trial_id'] / 'artifacts', cases[original['case_id']]['artifact'])
        records.append(dict(id=original['trial_id'], expected=original['status'], **result))
    print(json.dumps(records, indent=2))
    return 0 if all(r['status'] == r['expected'] for r in records) else 1


if __name__ == '__main__':
    raise SystemExit(main())
