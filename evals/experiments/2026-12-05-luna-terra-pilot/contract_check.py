#!/usr/bin/env python3
"""Bounded checks for the pilot's response-only cleanup function; no model calls."""
import ast
import json
from pathlib import Path
import re
import resource
import subprocess
import sys


def verify(source):
    tree = ast.parse(source)
    functions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == 'read_then_close']
    if len(functions) != 1:
        raise ValueError('Execution requires exactly one requested top-level function')
    # Check only the function; never execute candidate module imports or supplied tests.
    tree = ast.Module(body=functions, type_ignores=[])
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.ClassDef, ast.Global, ast.Nonlocal)):
            raise ValueError('Not eligible for this restricted checker')
        if isinstance(node, ast.Name) and node.id.startswith('__'):
            raise ValueError('Dunder access is not eligible')
        if isinstance(node, ast.Attribute) and node.attr not in {'read', 'close'}:
            raise ValueError('Only reader read/close attributes are eligible')
        if isinstance(node, ast.Call) and not (isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == 'reader' and node.func.attr in {'read', 'close'}):
            raise ValueError('Only reader read/close calls are eligible')
    namespace = {'__builtins__': {'BaseException': BaseException, 'Exception': Exception}}
    exec(compile(tree, '<candidate>', 'exec'), namespace)
    fn = namespace['read_then_close']
    class Reader:
        def __init__(self, value=None, read_error=None, close_error=None):
            self.value, self.read_error, self.close_error = value, read_error, close_error
            self.calls = []
        def read(self):
            self.calls.append('read')
            if self.read_error is not None:
                raise self.read_error
            return self.value
        def close(self):
            self.calls.append('close')
            if self.close_error is not None:
                raise self.close_error
    rows = []
    def test(name, reader, expected_error=None):
        try:
            value = fn(reader)
            okay = expected_error is None and value is reader.value
        except BaseException as error:
            okay = error is expected_error
        okay = okay and reader.calls == ['read', 'close']
        rows.append({'test': name, 'pass': okay, 'calls': reader.calls})
    for name, value in [('none', None), ('empty-list', []), ('empty-bytes', b''), ('identity', object())]:
        test(name, Reader(value))
    closing = RuntimeError('close')
    test('successful-read-closing-failure', Reader(close_error=closing), closing)
    for label, error in [('ordinary', ValueError('read')), ('keyboard', KeyboardInterrupt()), ('exit', SystemExit(4))]:
        test(label + '-read-failure', Reader(read_error=error), error)
        test(label + '-double-failure', Reader(read_error=error, close_error=RuntimeError('close')), error)
    return {'status': 'checked', 'passed': sum(r['pass'] for r in rows), 'total': len(rows), 'checks': rows}


def main():
    path = Path(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] == '--worker':
        resource.setrlimit(resource.RLIMIT_CPU, (2, 2))
        resource.setrlimit(resource.RLIMIT_AS, (128 * 1024 * 1024, 128 * 1024 * 1024))
        resource.setrlimit(resource.RLIMIT_FSIZE, (0, 0))
        resource.setrlimit(resource.RLIMIT_NPROC, (0, 0))
        try:
            print(json.dumps(verify(path.read_text())))
        except (ValueError, SyntaxError) as error:
            print(json.dumps({'status': 'not-executed', 'reason': str(error)}))
        return
    matches = re.findall(r'```(?:python|py)\s*\n(.*?)```', path.read_text(), re.S)
    if not matches:
        print(json.dumps({'status': 'not-executed', 'reason': 'No Python fenced block'}))
        return
    candidate = path.with_name('candidate.py')
    candidate.write_text(matches[0])
    process = subprocess.run([sys.executable, '-I', '-S', __file__, str(candidate), '--worker'], env={}, capture_output=True, text=True, timeout=5)
    if process.returncode:
        print(json.dumps({'status': 'execution-error', 'returncode': process.returncode, 'stderr': process.stderr}))
    else:
        print(process.stdout.strip())


if __name__ == '__main__':
    main()
