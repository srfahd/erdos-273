"""Independent supports and aggregation of the seventeen deletable charges."""
from collections import Counter
from itertools import combinations
from math import gcd
import sys
if __package__:
    from . import check
else:
    import check
from even210 import audit as base
from row270.sieve import task as direct

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions():
    core=check.core
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),
            70:(2,0),88:(2,0),100:(4,2)}
    zones={30:0,42:4,60:0,66:4,126:4,150:0,210:4}
    inputs=set(core.mixed)|set(core.domain(check.cut)[0][1])
    assert (set(binary)|set(zones))<=inputs
    assert not (set(binary)|set(zones))&set(check.labels)
    assert set(check.labels)<=set(core.mixed)
    count=0
    for m in inputs:
        d,y=binary.get(m,(1,0))
        g=gcd(m,144)
        expected={x%g for x in range(y,144,d) if m not in zones or x%6==zones[m]}
        assert expected=={i for i in range(g) if core.allowed(m,i,check.code,None,check.cut)}
        count+=g
    print("directions",count,"pure fees",base.diagram(check.cut))


def audit():
    check.install()
    assert check.code==(1,0,1,1,0,0,0,1,1,1)
    directions()
    core=check.core
    keys=[(k,w) for k,w in check.cert() if k[0]=="p"]
    charges={m:Counter() for m in check.labels}
    cross=set()
    for key,w in keys:
        _,z,l,u,d,e,f,order=key
        job,strip,delta=core.request(key,check.code,check.cut)
        assert not strip and not delta
        assert tuple(order)==job[2] and set(order)==set(core.mixed)
        base.compare(z,l,u,(d,e,f),check.tag)
        fees=core.geometry(z,l,u,check.cut)[1]
        assert not (set(fees)&set(charges))
        prices=core.task(job)
        if z not in cross:
            assert direct(job)==prices and core.task is not direct
            cross.add(z)
        grid=[x for x in range(144) if x%3+3*(x%2)==z and (x//2-u)%2**(l-1)==0]
        for m,row in charges.items():
            assert prices[m]>=0
            for i in {x%gcd(144,m) for x in grid}:row[i]+=w*prices[m]
    assert cross=={0,1,3,5}
    print("tests",len(keys),"direct price comparisons",len(core.mixed)*len(cross))
    assert core.S==10**16
    scale=10*sum(w for k,w in keys)
    fees=sorted((max(row.values())//scale,m) for m,row in charges.items())
    sums=[sum(p for p,m in subset) for subset in combinations(fees,9)]
    assert len(sums)==24310
    for mode in ("fast","signed"):
        lines=(check.here/(mode+".txt")).read_text().splitlines()
        assert lines[0].split()[:5]==["555T","111","regional","tests",str(len(keys))]
        value=int(lines[0].split()[-1])
        assert [f"{m} {p}" for p,m in fees]==lines[2:-2]
        assert value+min(sums)>0
        print(mode,len(sums),"subsets",value+min(sums))
    print("PASS")


if __name__=="__main__":
    assert sys.argv[1:]==["--signed"]
    audit()
