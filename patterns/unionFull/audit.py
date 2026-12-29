"""Combine the independent geometry, projection and row checks."""
from collections import Counter
import gzip,json

import check
from twoWeak import audit as a

if not __debug__:
    raise RuntimeError("Enable assertions")


def run():
    a.partition()
    sites=a.base.check.counts
    prior=Counter(c for kind,c,t in check.prev.manifest())
    assert len(prior)==9 and set(prior.values())=={10}
    assert set(sites)==set(prior)|{"553T","555T"}|set(check.cuts)
    assert len(check.cuts)==24
    print("nominal choices",sum(sites[c] for c in check.cuts))
    fees=sum(a.base.diagram(c) for c in check.cuts)
    check.prev.install(True)
    masks=0
    expected={}
    records=Counter()
    for (cut,tag),path in check.manifest().items():
        code=check.prev.code_for(cut,tag)
        masks+=a.directions(cut,code)
        with gzip.open(path) as stream:
            cert=json.load(stream)
        records.update(k[0] for k,v in cert)
        keys=[key for key,w in cert if key[0]=="p"]
        for k in keys:
            _,z,l,u,d,e,f,order=k
            a.compare(z,l,u,(d,e,f),code,True)
            a.strips(k,code,cut)
        expected[cut,tag]=len(keys)
    print("fees",fees,"residues",masks,"profiles",a.compare.cache_info().currsize)
    print("comparisons",len(expected),"records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        header,*rows=path.read_text().splitlines()
        assert header=="cut case tests margin"
        data=[r.split() for r in rows]
        assert list(expected)==[(c,t) for c,t,*_ in data]
        for c,t,n,r in data:
            assert expected[c,t]==int(n)
            assert int(r)>0
        for c in check.cuts:
            print(mode,c,*min((int(r),t) for cut,t,n,r in data if cut==c))
    print("PASS")


if __name__=="__main__":
    run()
