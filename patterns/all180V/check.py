"""Use the marked event of even210 only. Omit the modulus 180 altogether."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from odd150all import check as source

prev=source.prev
core=source.core
tags=source.tags
cuts=source.cuts


def allowed(m,r,code,u,c):
    if m in (150,210):return r%6 in (0,4)
    return prev.allowed(m,r,code,u,c)


legacy=core.request


def request(k,code,cut):
    (shape,caps,order,bands),s,d=legacy(k,code,cut)
    assert not s and not d
    return shape,caps,tuple(m for m in order if m!=180)+(180,),bands


def price(req):
    assert req[2][-1]==180
    return core.task(req)|{180:0}


def verify(cut,tag,cert,bounds):
    code=prev.code_for(tag)
    req={request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={k:price(k) for k in req}
    return core.check(code,cut,None,cert,bounds,jobs)


core.allowed=allowed
core.request=request


def overrides():
    orders,weights=json.load(gzip.open(here/"weights.gz"))
    assert len(weights)==21 and set(weights)<={c+"-"+b for c in cuts for b in tags}
    for cert in weights.values():
        for key,w in cert:
            if key[0]=="p":
                assert type(key[-1]) is int and 0<=key[-1]<len(orders)
                key[-1]=orders[key[-1]]
    return weights


def certs(cut,weights):
    data=source.certs(cut)
    return {tag:weights.get(cut+"-"+tag,data[tag]) for tag in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    print("geometry case tests margin")
    weights=overrides()
    for cut in cuts:
        data=certs(cut,weights)
        for tag in tags:
            tests,margin=verify(cut,tag,data[tag],bounds)
            print(cut,tag,tests,margin,flush=True)
            assert margin>0
