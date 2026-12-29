"""Simultaneous small 250 and 280 with no digit relation."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from evenPair import check as prev

core,lost,cut=prev.core,prev.lost,prev.cut
tags=tuple(t for t in prev.tags if t.endswith("4"))


def install():
    lost.positions=prev.position
    lost.prev.prev.cell=lambda z,caps,L,b,c:prev.base.single(0,caps,L,b,c,z,0)
    core.allowed=prev.allowed
    core.factors=lambda z,l,u,caps,code:lost.envelope(z,l,u,caps,code)[:3]
    core.request=lost.first.prev.request


def verify(tag,cert,bounds):
    code=prev.code_for(tag)
    req={core.request(k,code,cut) for k,v in cert if k[0]=="p"}
    jobs={k:prev.base.price(k) for k in req}
    return core.check(code,cut,None,cert,bounds,jobs)


def certs():
    data=json.load(gzip.open(here/(cut+".gz")))
    assert set(data)==set(tags)
    return data


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    print("geometry case tests margin")
    data=certs()
    for tag in tags:
        tests,margin=verify(tag,data[tag],bounds)
        print(cut,tag,tests,margin,flush=True)
        assert margin>0
