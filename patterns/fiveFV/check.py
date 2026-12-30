"""One bound for any violation among five required placements."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from leftRowFV import check as left
from right250FV import check as right
Q,t,core,cut,six=left.Q,left.t,left.core,left.cut,left.six
request,price,code_for=left.request,left.price,left.code_for
tags=tuple(q+"O"+k for q in "03" for k in "DBC")
targets=(240,280,330,378,420)


def side(tag):
    return left if tag[-1]=="D" else right


def position(z,t,j,k,params):
    return side(params[-2]).position(z,t,j,k,params)


def allowed(m,r,code,u,c):
    return side(code[-2]).allowed(m,r,code,u,c)


def install():
    left.install()
    six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={q+"O"+p for q in "03" for p in "DR"}
    return {tag:data[tag if tag[-1]=="D" else tag[:2]+"R"] for tag in tags}


def violation(m,r):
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
        for m in targets:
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
    for tag,cert in weights().items():
        run(tag,bounds,cert)
