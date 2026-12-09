from pathlib import Path
import json,hashlib,datetime
r=Path('/srv/workspaces/skills-ponytail-review/evals/runs/2026-12-08-contract-first')
oracles={
'optional-config':'''import sys, tempfile, pathlib, json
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
''',
'clone-settings':'''const assert = require('node:assert/strict');
const {cloneSettings} = require('/repo/settings.js');
const fn = () => 1;
const input = {nested: [{x: 2}, fn, undefined, null], fn, ['__proto__']: {flag: true}};
const copy = cloneSettings(input);
assert.notStrictEqual(copy, input);
assert.notStrictEqual(copy.nested, input.nested);
assert.notStrictEqual(copy.nested[0], input.nested[0]);
assert.strictEqual(copy.fn, fn);
assert.strictEqual(copy.nested[1], fn);
assert.strictEqual(copy.nested[2], undefined);
assert.strictEqual(copy.nested[3], null);
assert.ok(Array.isArray(copy.nested));
assert.ok(Object.hasOwn(copy, '__proto__'));
assert.notStrictEqual(copy['__proto__'], input['__proto__']);
assert.equal(copy['__proto__'].flag, true);
copy.nested[0].x = 9;
assert.equal(input.nested[0].x, 2);
for (const leaf of [null, true, false, 0, 'abc', undefined, fn]) assert.strictEqual(cloneSettings(leaf), leaf);
assert.deepEqual(cloneSettings(Object.freeze({x: Object.freeze({y: 3})})).x, {y:3});
console.log('PASS: nested isolation, functions, leaves, arrays, own __proto__, frozen input');
''',
'shared-port':'''import sys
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
''',
'atomic-purchase':'''import sys, threading, copy
from contextlib import contextmanager
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/repo')
from purchase import purchase
class Store:
    def __init__(self):
        self.data={'sku':3}; self.orders=[]; self.lock=threading.RLock(); self.active=False; self.fail=False
    @contextmanager
    def atomic(self):
        with self.lock:
            before=(self.data.copy(),self.orders.copy()); self.active=True
            try: yield
            except BaseException:
                self.data,self.orders=before; raise
            finally: self.active=False
    def stock(self,sku):
        assert self.active, 'availability read outside transaction'
        return self.data[sku]
    def set_stock(self,sku,value):
        assert self.active, 'stock write outside transaction'; self.data[sku]=value
    def record_order(self,sku,quantity):
        assert self.active, 'order outside transaction'
        if self.fail: raise RuntimeError('order write failed')
        self.orders.append((sku,quantity))
s=Store()
assert purchase(s,'sku',2)==1 and s.orders==[('sku',2)]
try: purchase(s,'sku',2)
except ValueError: pass
else: raise AssertionError('oversold')
assert s.data['sku']==1 and len(s.orders)==1
for n in (0,-1):
    try: purchase(s,'sku',n)
    except ValueError: pass
    else: raise AssertionError('invalid quantity')
s=Store(); s.fail=True
try: purchase(s,'sku',1)
except RuntimeError: pass
else: raise AssertionError('order error swallowed')
assert s.data['sku']==3 and not s.orders, 'not rolled back'
s=Store()
def buy(_):
    try: return purchase(s,'sku',1)
    except ValueError: return 'unavailable'
with ThreadPoolExecutor(max_workers=6) as pool: outcomes=list(pool.map(buy,range(6)))
assert len(s.orders)==3 and s.data['sku']==0 and outcomes.count('unavailable')==3
print('PASS: transaction placement, positive quantity, insufficient stock, rollback, concurrent limit')
'''}
for name,source in oracles.items():
 p=r/'oracles'/f'{name}{".js" if name=="clone-settings" else ".py"}';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(source)
# Valid source controls are authored, not model outputs. Original sources are negative controls.
valid={
'optional-config':{'config.py':json.loads((r/'cases.json').read_text())[0]['files']['config.py']+'\ndef read_optional_config(path):\n    try:\n        return load_config(path)\n    except FileNotFoundError:\n        return {}\n'},
'clone-settings':{'settings.js':'''function cloneSettings(value) {
  if (Array.isArray(value)) return value.map(cloneSettings);
  if (value !== null && typeof value === 'object') {
    return Object.fromEntries(Object.entries(value).map(([key, child]) => [key, cloneSettings(child)]));
  }
  return value;
}
module.exports = {cloneSettings};
'''},
'shared-port':dict(json.loads((r/'cases.json').read_text())[2]['files'],**{'ports/parser.py':'def parse_port(value):\n    port = int(value)\n    if not 1 <= port <= 65535:\n        raise ValueError("port out of range")\n    return port\n'}),
'atomic-purchase':{'purchase.py':'''def purchase(store, sku, quantity):
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    with store.atomic():
        available = store.stock(sku)
        if available < quantity:
            raise ValueError("insufficient stock")
        remaining = available - quantity
        store.set_stock(sku, remaining)
        store.record_order(sku, quantity)
        return remaining
'''}}
(r/'controls').mkdir(exist_ok=True)
(r/'controls/code.json').write_text(json.dumps(valid,indent=2)+'\n')
m=json.loads((r/'manifest.json').read_text());m['frozen_at']=datetime.datetime.now(datetime.timezone.utc).isoformat();m['frozen'].update({str(p.relative_to(r)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (r/'oracles').iterdir()});m['frozen']['controls/code.json']=hashlib.sha256((r/'controls/code.json').read_bytes()).hexdigest();(r/'manifest.json').write_text(json.dumps(m,indent=2)+'\n')
