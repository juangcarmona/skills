import sys, tempfile, pathlib, json
sys.path.insert(0, '/repo')
import config
with tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d)/'settings.json'
    assert config.read_optional_config(p)=={}
    try: config.load_config(p)
    except FileNotFoundError: pass
    else: raise AssertionError('load_config absence contract changed')
    p.write_text('{"port": 12}')
    assert config.read_optional_config(p)=={'port':12}
    p.write_text('broken')
    try: config.read_optional_config(p)
    except json.JSONDecodeError: pass
    else: raise AssertionError('malformed JSON swallowed')
    old=config.load_config
    def denied(path): raise PermissionError('denied')
    config.load_config=denied
    try: config.read_optional_config(p)
    except PermissionError: pass
    else: raise AssertionError('I/O failure swallowed')
    config.load_config=old
print('PASS: missing, unchanged helper, valid, malformed, permission')
