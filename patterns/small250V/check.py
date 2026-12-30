"""One bound for any violation among four required placements."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small280V import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,code_for=prev.request,prev.price,prev.code_for
cell,position,factors=prev.cell,prev.position,prev.factors
tags=tuple(q+k+"S" for q in "013" for k in "XBCDF")
targets=(112,240,330,378)


def allowed(m,r,code,u,c):
    if m in (280,420):return r%2==0
    return prev.allowed(m,r,code,u,c)


def install():
    prev.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k[:2].replace("C","B") for k in tags}
    for t in tags:yield t,data[t[:2].replace("C","B")]


def violation(m,r):
    if m==112:return r%4!=0
    return r%6!=4 if m in (330,378) else r%2!=0


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    total=sum(v for k,v in keys)
    gains=[]
    def report(prices,weight,gap):
        assert total==weight
        for m in (() if tag[1]=="X" else targets):
            f=prices[m]
            candidates=range(gcd(m,144))
            assert all(allowed(m,r,code,None,cut) for r in candidates)
            assert all(f[r]>=0 for r in candidates)
            unrestricted=max(f[r] for r in candidates)
            bad=max(f[r] for r in candidates if violation(m,r))
            gains.append((unrestricted-bad)*10**15//(core.S*total))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//total
    assert len(gains)==(0 if tag[1]=="X" else len(targets)) and n==len(keys)
    margin=val+add+min(gains,default=0)
    print(tag,n,val,add,*gains,margin,flush=True)
    assert margin>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit",*(str(x)+"[except-X]" for x in targets),"margin")
    for tag,cert in weights():
        run(tag,bounds,cert)
