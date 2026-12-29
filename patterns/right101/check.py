"""The right branch for 101 in 555T."""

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
tags=("SA","SC","H1","H3","Q0A","Q0C","Q1","Q2A","Q2C","Q3C",
      "Q3As","Q3A0","Q3A1","Q3A2","Q3A4")


def code_for(tag):
    return (*prev.code_for("101"),tag)


def source(tag,cut):
    if cut=="553T" and tag in ("Q2A","Q3A2"):
        return here/(cut+"-"+tag+".gz")
    return here/(tag+".gz")


def allowed(m,r,code,u,c):
    tag = code[-1]
    if m==250 and ("A" in tag or "C" in tag):
        return r%2==int("C" in tag)
    if m==352 and tag.startswith("Q3A"):
        return r%2==1 if tag[-1]=="s" else r%16==2*int(tag[-1])
    return d.allowed(m,r,(*code[:-1],"RS" if tag[0]=="S" else "R"+tag[:2]),u,c)


def position(z,t,j,k,params):
    tag = params[-1]
    a,b,c = prev.position(z,t,j,k,params[:-1])
    a += 8*("A" in tag)+200*(z==0 and j==0)
    if tag.startswith("Q"):
        b += int(t%8==0)
        c += int(t%4==int(tag[1]))
    if tag.startswith("H"):
        b += int(t%8==int(tag[1]))
    if tag.startswith("Q3A") and tag[-1]!="s":
        c += int(t==int(tag[-1]))
    return a,b,c


def install():
    d.install()
    six.positions = position
    core.allowed = allowed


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
    install()
    print("geometry case tests grouped margin")
    for cut in cuts:
        for tag in tags:
            row = test(tag,bounds,cut)
            print(*row,flush=True)
            assert row[-1]>0
