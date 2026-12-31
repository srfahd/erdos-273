"""Integrate the shortened rank-one events and the rank-zero union."""
from collections import Counter
from math import lcm
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from row270 import sieve as R
from unionR1L import direct


def run():
    assert sys.argv[3:]==["--signed"]
    check.install()
    seen=set()
    stats=Counter()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,v in cert:
            if k[0]!="p" or k[1]>=2:continue
            _,z,l,u,d,e,f,order=k
            req=check.request(k,code,check.cut)
            r,(zone,(job,flag,delta),union)=req
            shape,caps,order,bands=job
            assert not flag and not delta and zone==z and shape==((256>>l,)*81,5)
            if req in seen:continue
            seen.add(req)
            got=check.price(req)
            if z:
                literal=direct.direct((job,flag,delta,union))
                assert all(0<=got[m]-v<=3 for m,v in literal.items())
                stats["union"]+=len(literal)
                continue
            assert r==1+int(tag[0]=="F" and l>=2 and u%2)
            factor=lcm(*(x.denominator for line in bands for x in line))
            events=[]
            for (a,b),(n,_) in R.histogram(shape,R.A,R.J).items():
                assert b>=1
                active={m:p[2:] for m,p in check.core.mixed.items() if p[0]<=a and p[1]<=b}
                assert active[70]==(1,1,0)
                events.append((n*factor*(4-r),active))
                events.append((n*factor*r,active|{70:(2,1,0)}))
                discount=bands[int(b==1)][min(a,4)-1]
                if discount:
                    events.append((-n*4*int(factor*discount),{m:p for m,p in active.items() if not p[0]}))
            factor*=4
            assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*factor
            literal=R.experiment(caps,5,0)(order,events)
            for m in order:
                diff=got[m]-(literal.get(m,0)+factor-1)//factor
                assert 0<=diff<=1,(tag,k[:7],m,diff)
                stats["shortened"]+=1
                stats["upward"]+=diff
    print("distinct requests",len(seen))
    print("integrated",sorted(stats.items()))
    print("PASS")


if __name__=="__main__":run()
