"""Maximize the full weighted cost directly on each restricted domain."""
from functools import partial
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys
import check
from batch111 import audit as previous
from full420 import check as trial
from even280T import check as other

if not __debug__:
    raise RuntimeError("Enable assertions")
base=trial.base
core=base.core
here=Path(__file__).resolve().parent


def options(m):
    if m in (250,280):
        return ("1",) if m==250 else ("*",)
    return ("*","0") if m in (378,-330) else ("*",)


def permit(q,subset,m,r,code,u,cut):
    if m in subset:
        if m in (250,280):
            return r%2==1
        if m==378:
            return r%6!=4
        return r%6 not in (0,4)
    if m==330 and -330 in subset:
        return r%6!=4
    return previous.permit(q,(),m,r,code,u,cut)


def replay():
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    trial.install()
    bounds=core.revised(note,update)
    original,extra=check.load()
    assert set(extra)==previous.domains()
    names={r["source"] for block in extra.values() for r in block}
    weights=base.certificates(trial.here,trial.tags)|base.certificates(other.here,other.tags)
    assert names.isdisjoint(weights)
    weights.update(base.certificates(here,names))
    universe=(240,250,270,280,330,336,378,600)
    pairs=[p for p in combinations(universe,2)
           if 600 not in p or p[0] in (250,270,280,330)]
    assert len(pairs)==25
    labels=set(core.mixed) | set(core.domain(trial.cut)[0][1])
    assert set(universe)<=labels
    total=0
    margins=[]
    print("domain condition source tests direct-floor")
    for tag in sorted(extra):
        code=trial.code_for(tag)
        q=int(tag[-1])
        mask=tuple(map(int,tag[4:7]))
        assert code[7:]==(1,1,1,q,mask,(0,1,2,3))
        prepared={}
        for subset in [(330,), (240,-330), *pairs]:
            def rank(r):
                return r["base"]+sum(min(r["gain"][str(abs(m))][k] for k in options(m))
                                     for m in subset)
            src=max(original[tag]+extra[tag],key=rank)["source"]
            cert=weights[src]
            if src not in prepared:
                requests=[]
                for key,v in cert:
                    if key[0]!="p":continue
                    _,z,l,u,d,e,f,order=key
                    req=base.prev.request(key,code,trial.cut)
                    absent,depths,job=req
                    cells=range(u,16,2**(l-1))
                    hits=sum(z==1 or (z==0 and t%4 in mask) for t in cells)
                    assert {150,210}-set(absent)==({(150,210)[z]} if hits else set())
                    if hits:
                        assert sum(min(len(cells),2**(5-i)) for i in depths)==len(depths)*hits
                    assert job[2]==tuple(m for m in order if m not in absent)+absent
                    assert base.prev.b.envelope(z,l,u,(d,e,f),code)[3]==0
                    requests.append(req)
                prepared[src]=(len(requests),{r:base.price(r) for r in set(requests)})
            count,jobs=prepared[src]
            core.allowed=partial(permit,q,subset)
            for m in map(abs,subset):
                assert any(core.allowed(m,r,code,None,trial.cut) for r in range(gcd(m,144)))
            n,floor=core.check(code,trial.cut,None,cert,bounds,jobs)
            assert floor>0 and n==count
            print(tag,"+".join("330x" if m<0 else str(m) for m in subset),src,n,floor,flush=True)
            margins.append(floor)
            total+=n
        base.prev.prev.price.cache_clear()
        base.price.cache_clear()
    assert len(margins)==189
    print("strict",len(margins),"tests",total,"minimum",min(margins))
    print("PASS")


if __name__=="__main__":
    replay()
