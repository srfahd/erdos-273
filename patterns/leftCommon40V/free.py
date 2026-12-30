"""Verify the finite counts and per-address savings in the free assignments proof."""
from itertools import combinations
from math import gcd,lcm
from collections import Counter
import sys
if __package__:
    from . import permutation as p
else:
    import permutation as p

core,t=p.core,p.t
if not __debug__:
    raise RuntimeError("Enable assertions")


def costs(note,update):
    core.tables(note)
    bounds=core.revised(note,update)
    cut,tag="555T","111"
    cert=t.certs(cut,t.overrides())[tag]
    code=t.prev.code_for(tag)
    req={p.common.request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={k:core.task(k) for k in req}
    gains={}
    def report(rows,weight,gap):
        assert weight>0
        for m in sorted(p.D):
            places=range(gcd(m,144))
            assert all(core.allowed(m,r,code,None,cut) for r in places)
            best=max(rows[m][r] for r in places)
            small=max(rows[m][r] for r in places if r%2)
            gains[m]=(best-small)*10**15//(weight*core.S)
    count,base=core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert count==102 and set(gains)==set(p.D)
    print("base",base,"tests",count)
    print("savings",sorted(gains.items()))
    return base,gains


def verify(base,gains):
    assert lcm(16,6,5)==240 and lcm(4,9,5)==180
    assert lcm(4,6,5,7)==420
    for B in combinations(range(4),2):
        assert sum(5+(q==1) for q in B)+int(1 not in B)==11
    limits=Counter()
    for n in (22,23):
        for k in range(1,n-19):
            for fixed in combinations(p.D,k):
                free=set(p.D)-set(fixed)
                assert len(free)==20-k>=17
                costs=sorted((gains[m] for m in free),reverse=True)
                first=next(j for j in range(len(costs)+1) if base+sum(costs[:j])>0)
                limits[n,first-1]+=1
                assert first<=5
                if 126 in free:
                    assert len(free)>2*6
                    if n==22 and len(free)<=18:assert len(free)==18
                    continue
                odd=len(free)+1-first
                assert odd>=13
                if 280 in free:
                    assert 420 in free or {180,240}&free
                    assert 3+3+2<odd
                elif 420 in free:
                    if n==22:
                        assert 240 in free and max(4*2,7)<odd
                else:
                    assert n==23 and set(fixed)=={126,280,420}
                    assert {600,240}<=free
    print("case counts by (n, upper limit on even residues)",sorted(limits.items()))
    assert sum(limits.values())==1560
    assert 6*2<13
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    verify(*costs(*map(p.Path,sys.argv[1:3])))
