"""One bound for any violation among two required placements."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small250V import check as prev
from exterior60V import check as mark
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,code_for=prev.request,prev.price,prev.code_for
position,factors=prev.position,prev.factors
tags=tuple(q+k+"S"+h for q in "013" for k in "BCDF" for h in ("02" if q=="0" else "0"))
targets=(280,336)


def allowed(m,r,code,u,c):
    if m in (330,378):return r%6==4
    if m==240:return r%2==0
    return prev.allowed(m,r,code,u,c)


def cell(z,caps,a,b,c,s,omit,large):
    assert not large
    return mark.cell(z,caps,a,b,c,s,omit,large,"B",640)


def install():
    prev.install()
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k.replace("C","B") for k in tags}
    for t in tags:yield t,data[t.replace("C","B")]


def violation(m,r):
    return r%4!=0 if m==280 else r%12!=4


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    total=sum(v for k,v in keys)
    gains=[]
    def report(prices,weight,gap):
        assert total==weight
        for m in targets:
            f=prices[m]
            candidates=[r for r in range(gcd(m,144)) if allowed(m,r,code,None,cut)]
            assert all(f[r]>=0 for r in candidates)
            unrestricted=max(f[r] for r in candidates)
            bad=max(f[r] for r in candidates if violation(m,r))
            gains.append((unrestricted-bad)*10**15//(core.S*total))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//total
    assert len(gains)==len(targets) and n==len(keys)
    margin=val+add+min(gains)
    print(tag,n,val,add,*gains,margin,flush=True)
    assert margin>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit",*targets,"margin")
    for tag,cert in weights():
        run(tag,bounds,cert)
