import sys, threading, copy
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
