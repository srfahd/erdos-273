"""Diagnostic for two and four quarters with only 126 fixed."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from sixQuarters import check as prev

core,b,cut=prev.core,prev.b,prev.cut
tags=tuple(f"{bits}-{x}-{y}" for bits in ("101","111") for short in ("02","13","01","03")
           for x,y in (("0123",short),(short,"0123")))
code_for=prev.code_for
original=prev.request


def request(key,code,c):
    _,z,l=key[:3]
    absent,depths,job=original(key,code,c)
    if z<2 and l==1 and len(code[-2+z])==4:
        assert depths==(2,)
        depths=(1,)
    return absent,depths,job


def allowed(m,r,code,u,c):
    if m==126:return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,h,c=prev.position(z,t,j,k,params)
    return L,h+(z==1 and j%3==0),c


def install():
    prev.install()
    b.positions=position
    core.allowed=allowed
    core.request=request


def test(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={k:prev.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    assert all(not b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    prev.price.cache_clear()
    return tag,count,sum(len(depths)==2 for _,depths,_ in req),val


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    orders,weights=json.load(gzip.open(here/"weights.gz"))
    assert set(weights)==set(tags)
    print("case tests averages margin")
    for tag in tags:
        cert=weights[tag]
        for k,w in cert:
            if k[0]=="p":
                assert 0<=k[-1]<len(orders)
                k[-1]=orders[k[-1]]
        row=test(tag,bounds,cert)
        print(*row,flush=True)
