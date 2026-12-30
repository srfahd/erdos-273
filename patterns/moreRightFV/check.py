"""Five simultaneous placements for the remaining common-F case with 270 by 42."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from newRightFV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=("3NB","3NC")
code_for,cell,position=prev.code_for,prev.cell,prev.position
request,price,factors=prev.request,prev.price,prev.factors
allowed,install=prev.allowed,prev.install
targets=(198,462,336,420,280)


def wanted(m,r):
    if m in (198,462):return r%6==4
    if m in (336,420):return r%6==4 and r%4==0
    if m==280:return r%4==0
    raise AssertionError(m)


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    return dict.fromkeys(tags,data)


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
            bad=max([0]+[f[r] for r in candidates if not wanted(m,r)])
            gains.append((unrestricted-bad)*10**15//(core.S*total))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0
               for (_,z,l,u,d,e,f,order),v in keys)
    assert len(gains)==len(targets) and n==len(keys)
    margin=val+min(gains)
    print(tag,n,val,*gains,margin,flush=True)
    assert margin>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base",*targets,"margin")
    for tag,cert in weights().items():
        run(tag,bounds,cert)
