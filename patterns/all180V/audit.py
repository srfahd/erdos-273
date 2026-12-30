"""Independently recover the changed supports and all physical factors."""
from collections import Counter
from math import gcd

if __package__:
    from . import check
else:
    import check
from even210 import audit as base

if not __debug__:
    raise RuntimeError("Enable assertions")


def supports(cut,tag):
    total=base.supports(cut,tag)
    code=check.prev.code_for(tag)
    labels=set(check.core.mixed)|set(check.core.domain(cut)[0][1])
    assert {150,210}<=labels
    for m in labels:
        g=gcd(m,144)
        actual={r for r in range(g) if check.core.allowed(m,r,code,None,cut)}
        if m in (150,210):
            expected={r%g for r in range(0,144,2) if r%3 in (0,1)}
        else:
            expected={r for r in range(g) if check.prev.allowed(m,r,code,None,cut)}
        assert actual==expected
    return total


def run():
    base.partition()
    expected={}
    records=Counter()
    masks=fees=0
    weights=check.overrides()
    local=len(weights)
    mixed=set(check.core.mixed)-{180}
    assert len(mixed)==516 and check.core.mixed[180]==(2,2,1,0,0)
    for cut in check.cuts:
        fees+=base.diagram(cut)
        certs=check.certs(cut,weights)
        assert 180 not in check.core.domain(cut)[0][1]
        for tag in check.tags:
            masks+=supports(cut,tag)
            cert=certs[tag]
            records.update(k[0] for k,v in cert)
            keys=[key for key,w in cert if key[0]=="p"]
            code=check.prev.code_for(tag)
            assert code[:7]==(1,0,1,1,0,0,0)
            for key in keys:
                _,z,l,u,d,e,f,order=key
                job=check.request(key,code,cut)
                shape,pure=check.prev.geometry(z,l,u,cut)
                assert 180 not in pure and job[0]==shape
                sub=tuple(m for m in order if m!=180)
                assert set(sub)==mixed and len(sub)==516 and job[2]==sub+(180,)
                base.compare(z,l,u,(d,e,f),tag)
            expected[cut,tag]=len(keys)
    print("fees",fees,"residues",masks,"profiles",base.compare.cache_info().currsize)
    print("comparisons",len(expected),"local",local,"inherited",len(expected)-local)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="geometry case tests margin"
        data=[r.split() for r in rows]
        assert list(expected)==[(c,t) for c,t,n,r in data]
        assert all(expected[c,t]==int(n) and int(r)>0 for c,t,n,r in data)
        print(mode,"minimum",*min((int(r),c,t) for c,t,n,r in data))
    print("PASS")


if __name__=="__main__":
    run()
