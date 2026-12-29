"""Twelve pre-R cases for each of 333D, 335D and 335T."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from aheadWide import check as prev

core, first, Q, octets = prev.core, prev.first, prev.Q, prev.octets
cuts = ("333D","335D","335T")
names = ("000","001","010","011","100","101","110","111A","111B","111C","S","L")
replaced = {"000","001","110","111A","111C","L"}


secondary = {"335D111B","335T110","335T111A","335T111C"}


def source(tag,cut):
    if cut+tag in secondary:
        return here/(cut+tag+".gz")
    if tag in replaced:
        return here/(tag+".gz")
    return prev.here/(tag+".gz")


def variants(tag):
    if tag=="L":
        for y in (0,1):
            yield (1,0,1,1,0,0,0,1,1,1,4,tag,y)
    else:
        yield prev.code_for(tag)


def positions(z,t,j,k,params):
    s,h,p,branch,tag,y = params
    L,b,c,_,_ = prev.positions(z,t,j,k,(s,h,p,branch))
    return L+200*int(tag=="L" and z==1 and j==y),b,c,0,0


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    bands,high,pure,credit = prev.prev.one(z,l,u,caps,code[7:13],0)
    if l==4:
        shape = octets.geometry(z,l,u,cuts[0])[0]
        assert all(octets.geometry(z,l,u,c)[0]==shape for c in cuts)
        assert all(a>=4 for a,b in core.histogram(shape,core.A,core.J))
        bands = tuple(row[:2]+(row[3],)*2 for row in bands)
    return bands,high,pure,credit


def install():
    prev.install()
    prev.prev.positions = positions
    core.factors = lambda z,l,u,caps,code: envelope(z,l,u,caps,code)[:3]


def verify(tag,cut,code,bounds):
    with gzip.open(source(tag,cut)) as stream:
        cert = json.load(stream)
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [first.request(k,code,cut) for k,v in keys]
    jobs = {k:first.price(k) for k in set(req)}
    count,old = core.check(code,cut,None,cert,bounds,jobs)
    weight = sum(v for k,v in keys)
    credit = sum(v*envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order),v in keys)
    extra = credit*10**15//weight
    print(tag,code[12],cut,count,sum(g for k,g in req),old,extra,old+extra,flush=True)
    assert old+extra > 0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    assert replaced | secondary == {p.stem for p in here.glob("*.gz")}
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    print("case ninth geometry tests grouped base credit margin")
    for tag in names:
        for code in variants(tag):
            for cut in cuts:
                verify(tag,cut,code,bounds)
        first.price.cache_clear()
