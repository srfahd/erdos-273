"""Reconstruct the projected supports, coefficients and case split."""
from collections import Counter
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from tryR0 import audit as previous

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(tag):
    cut=check.cut
    code=check.prev.prev.code_for(tag[:3])
    kind=tag[-1]
    total=previous.base.supports(cut,tag[:3])
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert {126,150,210,280,420}<=labels
    zones={150:{0},210:{4}}
    if kind!="B":zones[126]={0,1,2,3,5}
    if kind!="R":zones[280]={1,3,5}
    if kind!="U":zones[420]={1,3,5}
    for m in labels:
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,cut,kind)}
        if m in zones:
            expected={r%g for r in range(144) if r%6 in zones[m]}
        else:
            expected={r for r in range(g) if check.prev.prev.allowed(m,r,code,None,cut)}
        assert actual==expected
    return total


def coverage():
    have=set()
    for bits in range(8):
        for active,p,q in product(range(2),repeat=3):
            hits=[]
            if not (p or q):hits.append("B")
            if not (active or q):hits.append("R")
            if not (active or p):hits.append("U")
            assert bool(hits)==(active+p+q<2)
            have.update(f"{bits:03b}"+kind for kind in hits)
    assert have==set(check.tags) and len(have)==24


def run():
    coverage()
    previous.base.partition()
    expected={}
    records=Counter()
    masks=0
    fees=previous.base.diagram(check.cut)
    certs=check.certs()
    for tag in check.tags:
        masks+=supports(tag)
        cert=certs[tag]
        records.update(k[0] for k,v in cert)
        keys=[key for key,w in cert if key[0]=="p"]
        for _,z,l,u,d,e,f,order in keys:
            previous.compare(z,l,u,(d,e,f),tag[:3])
        expected[check.cut,tag]=len(keys)
    print("fees",fees,"residues",masks,"profiles",previous.compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="geometry case tests margin"
        data=[r.split() for r in rows]
        assert list(expected)==[(c,t) for c,t,n,r in data]
        assert all(expected[c,t]==int(n) and int(r)>0 for c,t,n,r in data)
        for k in "BRU":
            print(mode,k,*min((int(r),c,t) for c,t,n,r in data if t[-1]==k))
    print("PASS")


if __name__=="__main__":
    run()
