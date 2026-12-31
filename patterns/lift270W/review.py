"""Reprice every affected test of avoid270W using literal rank events."""
from math import lcm
import check as C
import sys
if sys.argv[3:]!=["--signed"]:raise ValueError("Compare with the signed evaluator")
from row270 import sieve as R
C.install()
from unionR1L import direct as joint
from collections import Counter
count=pricecount=diff=0
totals=Counter()
prices={}
for tag,cert in C.weights().items():
   if tag!='M30i9':continue
   for k,t in cert:
    if k[0]!='p' or k[1] not in (0,1):continue
    order=k[-1]
    code=C.code_for(tag)
    r,data=C.request(k,code,C.cut)
    if k[1]:
        assert r==0
        if data not in prices:
            z,(job,flag,delta),union=data
            got=C.prev.price(data)
            raw=joint.direct((job,flag,delta,union))
            prices[data]=Counter(got[n]-x for n,x in raw.items())
            assert set(got)==set(raw) and set(prices[data])<={0,1,2,3}
        totals.update(prices[data])
        continue
    if not r:continue
    z,(job,_,_),_=data
    shape,caps,order,bands=job
    factor=lcm(*(x.denominator for line in bands for x in line))
    price=R.experiment(caps,5,0)
    def direct(e):
        events=[]
        for (a,b),(n,_) in R.histogram(shape,R.A,R.J).items():
            allowed={m:t[2:] for m,t in C.core.mixed.items() if t[0]<=a and t[1]<=b}
            assert allowed[70]==(1,1,0)
            allowed[70]=(e,1,0)
            events.append((n*factor,allowed))
            reduction=bands[int(b==1)][min(a,4)-1]
            if reduction:
                events.append((-int(n*factor*reduction),{m:v for m,v in allowed.items() if v[0]==0}))
        return {m:(v+factor-1)//factor for m,v in price(order,events).items()}
    ordinary=direct(1)
    virtual=direct(2)
    assert ordinary==C.prev.price(data)
    assert virtual==C.lift.virtual(job)
    mixed=C.lift.price((r,data))
    assert r==1
    assert all(4*mixed[m]-3<=(4-r)*ordinary[m]+r*virtual[m]<=4*mixed[m] for m in order)
    diff+=sum(ordinary[m]!=virtual[m] for m in order)
    pricecount+=len(order)
    count+=1
print('R0 K',count,pricecount,diff)
print('R1',len(prices),sum(totals.values()),sorted(totals.items()))
print('PASS')
