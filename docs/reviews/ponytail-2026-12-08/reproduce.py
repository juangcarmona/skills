"""Replay seven bounded offline probes against the exact public Ponytail snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import subprocess

ROOT = Path(__file__).resolve().parent


def reproduce(source):
    inventory = json.loads((ROOT / 'inventory.json').read_text())
    for item in inventory['files']:
        path = source / item['path']
        if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest() != item['sha256']:
            raise ValueError(f'not the reviewed source snapshot: {item["path"]}')
    records = []
    for language, command, script in [('python', ['/usr/bin/python3','-I','/probe.py'], 'probes.py'), ('node', ['/usr/bin/node','/probe.js'], 'probes.js')]:
        mount = '/probe.py' if language == 'python' else '/probe.js'
        args = ['bwrap','--unshare-user','--unshare-pid','--unshare-net','--unshare-ipc','--die-with-parent','--new-session','--clearenv','--ro-bind','/usr','/usr','--ro-bind','/lib','/lib','--ro-bind','/lib64','/lib64','--proc','/proc','--dev','/dev','--tmpfs','/tmp','--ro-bind',str(source),'/reference','--ro-bind',str(ROOT/script),mount,'--setenv','PYTHONDONTWRITEBYTECODE','1',*command]
        def limits():
            for kind, value in [(resource.RLIMIT_CPU,10),(resource.RLIMIT_AS,1024**3),(resource.RLIMIT_FSIZE,2*1024**2),(resource.RLIMIT_NOFILE,64)]:
                resource.setrlimit(kind,(value,value))
        process = subprocess.run(args,capture_output=True,text=True,timeout=15,preexec_fn=limits)
        observed = json.loads(process.stdout) if process.returncode == 0 else []
        if process.returncode != 0 or not observed or not all(r['reproduced'] for r in observed):
            raise RuntimeError(f'{language} probe failed: {process.stdout}\n{process.stderr}')
        records.append(dict(language=language,command=args,exit_code=process.returncode,output=observed,stderr=process.stderr))
    return dict(kind='offline-source-audit',model_calls=0,source_commit=inventory['commit'],containment='Networkless namespace; read-only public source; temporary writable state; CPU 10s, wall 15s, address 1GiB, output-file 2MiB, 64 descriptors. No cgroup process-count or tmpfs quota.',records=records)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',required=True,type=Path)
    parser.add_argument('--output',type=Path)
    args = parser.parse_args()
    result = reproduce(args.source.resolve())
    text = json.dumps(result,indent=2)+'\n'
    if args.output:
        args.output.write_text(text)
    print(text)
