from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from half240V import check
from spot240 import four
if not __debug__:raise RuntimeError('Assertions required')
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
check.core.tables(Path(sys.argv[1]))
check.install()
assert sys.argv[-1]=='--signed'
certs=check.certificates()
requests=Counter()
for tag,cert in certs.items():
    code=check.code_for(tag)
    for k,w in cert:
        if k[0]!='p' or k[1]!=0:continue
        req=check.request(k,code,check.cut)
        a,b=req[1][-1][-1]
        if a[2]!=a[3] or b[2]!=b[3]:
            requests[req]+=1
print('requests with unequal final strips',len(requests),sum(requests.values()))
old=check.core.task
prices=Counter()
def compare(req):
    exact=old(req)
    fast=four.accelerate(req)
    assert exact.keys()==fast.keys()
    for m in fast:
        assert fast[m]>=exact[m]
        prices[fast[m]-exact[m]]+=1
    return exact
check.core.task=compare
for req in requests:check.price(req)
print('price differences',sorted(prices.items()))
print('PASS')
