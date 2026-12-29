"""Positions of 112 and 88 in four orientations with 270 in region zero."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from prefix270 import check as t

core, first, six, Q, prev, d = t.core,t.first,t.six,t.Q,t.prev,t.d
names = ("010","011","100","110")
choices = (("S","H0","H1","Q0","Q1","Q2"),
           ("S","H1","H3","Q0","Q1","Q2","Q3"))
tags = tuple(name+"-"+addr for name in names for addr in choices[int(name[0])])
cut = "555T"


def addresses(tag):
    name,addr = tag.split("-")
    if addr=="S":
        return name,9,4
    if addr[0]=="H":
        return name,int(addr[1]),4
    return name,2*(name[0]=="0"),int(addr[1])


def allowed(m,r,code,u,c):
    name,e,q = addresses(code[-1])
    if m==112:
        return r%2==1 if e==9 else r%16==2*e
    if m==88 and q!=4:
        return r%8==2*q
    return t.allowed(m,r,prev.code_for(name+"-R"),u,c)


def position(z,x,j,k,params):
    name,e,q = addresses(params[-1])
    a,b,c = t.position(z,x,j,k,(name+"-R",))
    return a,b+(x%8==e),c+(x%4==q)


def install():
    t.install()
    six.positions = position
    core.allowed = allowed


def verify(cut,tag,bounds):
    code = prev.code_for(tag)
    assert code[0]!=code[1] and code[4]==0
    cert = json.load(gzip.open(here/(tag+".gz")))
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [d.request(k,code,cut) for k,v in keys]
    jobs = {k:d.price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    weight = sum(v for k,v in keys)
    extra = t.overlap(tag[:3]+"-R",keys)*10**15//weight
    print(tag,count,sum(g for z,(k,g) in req),val,extra,val+extra,flush=True)
    first.price.cache_clear()
    assert val+extra>0


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    print("case tests grouped base credit margin")
    for tag in tags:
        verify(cut,tag,bounds)
