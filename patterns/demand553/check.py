"""Replay the comparison for 270 in the actual 553T diagrams."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from demand270 import check as d

core, first, six, prev=d.core,d.first,d.six,d.prev
install, request, price, allowed, cell=d.install,d.request,d.price,d.allowed,d.cell
cut="553T"
tags=d.tags
local={"X"}


def source(tag):
    return (here if tag in local else d.here)/(tag+".gz")


def verify(tag,bounds):
    code = prev.code_for(tag)
    cert = json.load(gzip.open(source(tag)))
    keys = [k for k,v in cert if k[0]=="p"]
    req = [request(k,code,cut) for k in keys]
    jobs = {k:price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,sum(g for z,(k,g) in req),val,flush=True)
    first.price.cache_clear()
    assert val>0


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert local=={p.stem for p in here.glob("*.gz")}
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests grouped margin")
    for tag in tags:verify(tag,bounds)
