"""The last sixteenth of 352 under orientation 101 in 553T."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from finish101 import check as w

d=w.d

core, first, prev, six, Q=d.core,d.first,d.prev,d.six,d.Q
cut="553T"
tags=w.tags
local={"G","02","12"}
code_for,allowed,position,cell,install=w.code_for,w.allowed,w.position,w.cell,w.install


def source(tag):
    return (here if tag in local else w.here)/(tag+".gz")


def test(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(source(tag)))
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[d.request(k,code,cut) for k,v in keys]
    jobs={k:d.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.t.envelope(z,l,u,(a,b,c),code)[3]
               for (_,z,l,u,a,b,c,order),v in keys)
    extra=credit*10**15//weight
    first.price.cache_clear()
    return tag,count,sum(g for z,(k,g) in req),val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert local=={p.stem for p in here.glob("*.gz")}
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests grouped base credit margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
