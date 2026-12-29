"""Audit all six orientations with 270 on the large parity in geometry 553T."""

from collections import Counter
from types import SimpleNamespace
from itertools import product
import gzip
import json

if __package__:
    from . import check
else:
    import check
from prefix270 import audit as ta
from residual270 import audit as ra
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def geometry(z,l,u):
    shape,_=check.core.geometry(z,l,u,"553T")
    if z<2:
        assert shape==((256>>l,)*81,5)
    elif z==3:
        assert shape==((35,)*26+(3,)*27,5)
    else:
        assert z==5 and shape==((47,)*42,5)


def verify():
    placements = Counter()
    for name in ("000","001","010","011","100","110"):
        for x,y in product(range(16),range(0,8,2)):
            address = "R" if name in ("000","001") else ra.classify(name,x,y)
            for k,j in product(range(2),range(9)):
                label = address if k==0 else "L"+str(int(j%3!=0))
                placements[name+"-"+label]+=1
    assert sum(placements.values())==6912
    assert len(placements)==40 and check.cut=="553T"
    assert set(placements)=={k for mod,tags in check.cases for k in tags}
    assert set(check.replacements)=={p.stem for p in check.here.glob("*.gz")}
    assert set(check.replacements)<=set(placements)
    print("placements",sorted(placements.items()))
    records = Counter()
    locations = full = omissions = grouped = 0
    expected = []
    ordinary = check.first.price
    check.first.price = lambda req:{70:7,210:11,100:22}
    for mod,tags in check.cases:
        mod.install()
        aux = ta if mod is check.t else ra
        assert aux.check is mod
        octets.geometry = geometry
        octets.check = SimpleNamespace(prev=SimpleNamespace(cell=check.d.marked),
                                       envelope=check.prev.t.envelope)
        octets.counts = aux.counts
        octets.direct = aux.direct
        for tag in tags:
            code = check.prev.code_for(tag)
            assert code[0]!=code[1] and code[4]==0
            locations += aux.directions(code,"553T")
            cert = json.load(gzip.open(check.source(mod,tag)))
            keys = [k for k,v in cert if k[0]=="p"]
            aux.verify_overlap(tag,[(k,v) for k,v in cert if k[0]=="p"])
            records.update(k[0] for k,v in cert)
            active = 0
            octets.compare.cache_clear()
            for key in keys:
                _,z,l,u,d,e,f,order = key
                full += octets.compare(z,l,u,(d,e,f),code)
                req = check.d.request(key,code,"553T")
                assert req[0]==z and req[1][1]==(z==1 and 2000<=7*(1000-e))
                assert check.d.price(req)=={70:0 if z==0 else 7,210:11,100:22}
                omissions += int(z==0)
                active += req[1][1]
            grouped += active
            expected.append((tag,len(keys),active))
    check.first.price = ordinary
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("omissions",omissions,"grouped",grouped)
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        rows = [s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n),int(g)) for t,n,g,b,v,r in rows]
        assert all(int(b)+int(v)==int(r) for t,n,g,b,v,r in rows)
        margin,tag = min((int(r),t) for t,n,g,b,v,r in rows)
        assert margin>0
        print(mode,margin,tag)
    print("PASS")


if __name__=="__main__":
    verify()
