"""Charge private points of 540 by their lifts and their projections to 7."""
from fractions import Fraction as Q
from math import lcm
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
m,core,t,cut=check.m,check.core,check.t,check.cut
M=lcm(540,125,16)
assert M==54000


def compare(tag,cert,bounds):
    code=m.code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    jobs={r:m.price(r) for r in {m.request(k,code,cut) for k,v in tests}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    def report(prices,w,gap):
        assert w==sum(v for k,v in tests)
        cost=max(prices[540][r] for r in range(36) if m.allowed(540,r,code,None,cut))
        due=gap+credit+Q(cost,core.S)
        def rate(z0,i,columns=7):
            return sum(v*Q(1000,M*(1000-d))*min(1,Q(1000*columns,7*(1000-e)))
                       for (_,z,l,u,d,e,f,order),v in tests
                       if z==z0 and i%2**(l-1)==u)
        H=sum(rate(0,i) for i in range(0,8,2))
        K=sum(rate(1,i) for i in range(1,8,2))
        quarter=sum(rate(1,i) for i in (3,7))
        four=sum(rate(1,i,4) for i in range(1,8,2))
        costs=19*H,19*K,25*quarter,25*four
        margins=[(due-v)*10**15//w for v in costs]
        assert min(margins)>0
        print(tag,len(tests),due*10**15//w,*margins,flush=True)
    core.check(code,cut,None,cert,bounds,jobs,report=report)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    assert 540 not in m.skip and core.mixed[540]==(2,3,1,0,0)
    print("case tests absence left19 right19 quarter four-columns")
    for tag,cert in m.weights():compare(tag,cert,bounds)
    print("PASS")
