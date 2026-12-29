"""The two relative thirds of 270 for 101 in 553T and 555T."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from close270 import check as d

core, first, prev, six, Q = d.core,d.first,d.prev,d.six,d.Q
cell,marked,request,price = d.cell,d.marked,d.request,d.price
cuts=("555T","553T")
tags=tuple(a+b for a in ("L0","L1") for b in d.suffixes)


def code_for(tag):
    return (*prev.code_for("101"),tag)


def source(tag,cut):
    return here/("555T"+"-"+tag[2:]+".gz")


def test(tag,bounds,cut):
    code = code_for(tag)
    cert = json.load(gzip.open(source(tag,cut)))
    keys = [k for k,v in cert if k[0]=="p"]
    req = [request(k,code,cut) for k in keys]
    jobs = {k:price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    first.price.cache_clear()
    return cut,tag,count,sum(g for z,(k,g) in req),val


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert {source(tag,cut) for tag in tags for cut in cuts}==set(here.glob("*.gz"))
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    d.install()
    print("geometry case tests grouped margin")
    for cut in cuts:
        for tag in tags:
            row = test(tag,bounds,cut)
            print(*row,flush=True)
            assert row[-1]>0
