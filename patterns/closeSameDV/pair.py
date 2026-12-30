"""One bound for any violation among 198 and 462 in case 0DS2."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same112DV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,code_for=prev.request,prev.price,prev.code_for
allowed,install=prev.allowed,prev.install
targets=(198,462)


def weights():
    with gzip.open(here/"pair.gz") as stream:yield "0DS2",json.load(stream)


def violation(m,r):
    return r%6!=4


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
