import sys
sys.path.insert(0, '/repo')
from ports import parse_port
from ports.parser import parse_port as internal
from cli import configure
from service import listen
assert parse_port is internal
for s in ('1','65535',' 80 ','+42'):
    expected=int(s)
    assert parse_port(s)==expected
    assert configure(s)=={'port':expected}
    assert listen(s)==expected
for s in ('0','-1','65536','bad',''):
    for call in (parse_port,configure,listen):
        try: call(s)
        except ValueError: pass
        else: raise AssertionError(f'{call.__name__} accepted {s}')
print('PASS: public identity, both consumers, range edges and invalid strings')
