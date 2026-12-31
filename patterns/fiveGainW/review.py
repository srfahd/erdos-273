"""Reprice every affected test of the F cases using literal rank events."""
from math import lcm
import check as C
import sys
if sys.argv[3:]!=["--signed"]:raise ValueError("Compare with the signed evaluator")
from row270 import sieve as R
C.install()
count=pricecount=diff=0
seen=set()
for tag,cert in C.weights().items():
   code=C.code_for(tag)
   for k,t in cert:
    if k[0]!='p' or k[1]!=0:continue
    order=k[-1]
    code=C.code_for(tag)
    how,data=C.request(k,code,C.cut)
    assert how
    if data in seen:continue
    seen.add(data)
    r=1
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
    assert ordinary==C.parent.prev.price(data)

    mixed=C.price((how,data))
    assert r==1
    assert all(4*mixed[m]-3<=(4-r)*ordinary[m]+r*virtual[m]<=4*mixed[m] for m in order)
    diff+=sum(ordinary[m]!=virtual[m] for m in order)
    pricecount+=len(order)
    count+=1
print('PASS',count,pricecount,diff)
