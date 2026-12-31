"""Delete 1008 explicitly and reconstruct the two exception rates."""
from fractions import Fraction as Q
from math import gcd,lcm
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from supportDKX import audit as base
P=check.P
core=check.core
assert lcm(P,1008)==7*P and gcd(P,1008)==144
assert [P//lcm(144,n) for n in (108,432,576)]==[144,144,108]


def run():
    assert sys.argv[3:]==["--signed"]
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    check.install()
    base.prior.check=base.check
    base.octets.geometry=base.digits.previous.geometry
    base.octets.check=base.check.t
    base.octets.direct=base.prior.direct
    pending=base.transport()
    expected=[]
    for tag,cert in check.weights():
        pending.remove(tag)
        code=check.code_for(tag)
        base.addresses(tag,code)
        base.octets.counts=lambda z,t,j,slot:base.counts(z,t,j,tag)
        tests=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={}
        direct={3:Q(),5:Q()}
        extra=Q()
        weight=0
        for key,v in tests:
            _,z,l,u,d,e,f,order=key
            base.stats["cells"]+=base.octets.compare(z,l,u,(d,e,f),code)
            req=check.request(key,code,check.cut)
            assert 1008 not in req[1]
            if req not in jobs:jobs[req]={**check.price(req),1008:0}
            if z>=3:
                assert l==1 and (u==0 or (z,u)==(3,3))
                direct[z]+=v*Q(1000,1000-e)/lcm(P,1008)
            extra+=v*check.t.envelope(z,l,u,(d,e,f),code)[3]
            weight+=v
        count,gap=core.check(code,check.cut,None,cert,bounds,jobs)
        assert count==len(tests)
        # Reconstruct the lower endpoints from two independent floors.
        low=Q(gap*weight,10**15)+extra
        high=low+Q(weight,10**15)
        cells=[]
        for rate in direct.values():
            k=-(-low//rate)
            assert rate*(k-1)<low<high<=rate*k
            cells.append(k)
        assert min(cells)>324
        lower=(low-324*max(direct.values()))*10**15//weight
        expected.append((tag,count,cells,lower))
    assert not pending
    print("cases",len(expected),"tests",sum(n for _,n,_,_ in expected))
    for k,n in sorted(base.stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=(check.here/(mode+".txt")).read_text().splitlines()
        assert rows[-1]=="PASS" and len(rows)==len(expected)+2
        for text,(tag,n,k,lower) in zip(rows[1:-1],expected):
            key,tests,x,y,floor=text.split()
            assert key==tag and int(tests)==n and [int(x),int(y)]==k
            assert int(floor)>0
            if mode=="signed":assert int(floor)-lower in (0,1)
        print(mode,"minimum private",min(min(k) for _,n,k,lower in expected))
    print("PASS")


if __name__=="__main__":run()
