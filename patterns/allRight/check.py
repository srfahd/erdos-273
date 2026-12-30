"""Omit two quarters of 210, keeping all of 150."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from unionMasks import check as prev

core,b,cut,Q=prev.core,prev.b,prev.cut,prev.Q
tags=tuple(f"{bits}-{m}" for bits in ("101","111") for m in ("01","03","13"))
allowed=prev.allowed
position=prev.position
full=prev.full
envelope=prev.envelope


def code_for(tag):
    bits,m=tag.split("-")
    code=prev.code_for(bits+"-99")
    return code[:-1]+(tuple(map(int,m)),)


def request(key,code,c):
    use,job=prev.request(key,code,c)
    if key[1]==0:
        absent,depths,price=job
        assert absent==(210,)
        return False,(absent,(1,),price)
    return use,job


def install():
    prev.install()
    core.request=request


def test(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[key for key,w in cert if key[0]=="p"]
    req=[request(key,code,cut) for key in keys]
    jobs={r:prev.price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    prev.prev.price.cache_clear()
    return tag,count,sum(use for use,job in req),val


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {p.stem for p in here.glob("*.gz")}==set(tags)
    print("case tests union margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
