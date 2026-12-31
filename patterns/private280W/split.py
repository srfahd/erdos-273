"""Insert the ordinary endpoint 8/27 for the ternary support of 70 and delete 280."""
from collections import Counter
from math import lcm
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from row270 import sieve as R


def run():
    assert sys.argv[3:]==["--signed"]
    check.install()
    seen=set()
    stats=Counter()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,v in cert:
            if k[0]!="p" or k[1]!=0:continue
            _,z,l,u,d,e,f,order=k
            req=check.request(k,code,check.cut)
            mode,(zone,(job,_,_),_)=req
            shape,caps,order,bands=job
            assert mode=='T' and not zone and shape==((256>>l,)*81,5)
            stats["selected"]+=1
            if req in seen:continue
            seen.add(req)
            factor=lcm(*(x.denominator for line in bands for x in line))
            events=[]
            for a in range(l,R.A+1):
                width=2**(R.A-a-(a<R.A))
                for b in range(1,R.J+1):
                    lo=0 if b==R.J else 3**(R.J-b-1)
                    hi=3**(R.J-b)
                    split=min(hi,max(lo,8*3**(R.J-3)))
                    active={m:p[2:] for m,p in check.core.mixed.items() if p[0]<=a and p[1]<=b and m!=280}
                    without={m:p for m,p in active.items() if m!=70}
                    if split>lo:events.append(((split-lo)*width*factor,active))
                    if split<hi:events.append(((hi-split)*width*factor,without))
                    discount=bands[int(b==1)][min(a,4)-1]
                    if discount:
                        events.append((-(hi-lo)*width*int(factor*discount),{m:p for m,p in active.items() if m%5}))
            assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*factor
            direct=R.experiment(caps,5,0)(order,events)
            got=check.price(req)
            assert got[280]==0
            assert set(got)==set(order) and len(order)==517
            for n in order:
                diff=got[n]-(direct.get(n,0)+factor-1)//factor
                assert 0<=diff<=1,(tag,k[:7],n,diff)
                stats["upward"]+=int(diff>0)
                stats["prices"]+=1
    print("tests",stats["selected"],"distinct",len(seen))
    print("prices",stats["prices"],"one unit upward",stats["upward"])
    print("PASS")


if __name__=="__main__":run()
