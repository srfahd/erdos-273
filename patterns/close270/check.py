"""The relative ninth of 270 and seven addresses of 112 and 88."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from demand270 import check as d

core, first, prev, six, Q = d.core,d.first,d.prev,d.six,d.Q
cell,marked,request,price = d.cell,d.marked,d.request,d.price
cut = "555T"
suffixes = ("S","H1","H3","Q0","Q1","Q2","Q3")
tags = tuple(a+b for a in ("R","L0","L1") for b in suffixes)


def code_for(tag):
    return (*prev.code_for("X" if tag.startswith("L") else "R"),tag)


def source(tag):
    key = "L"+tag[2:] if tag[0]=="L" else tag
    return here/(key+".gz")


def allowed(m,r,code,u,c):
    tag = code[-1]
    sub = tag[1:] if tag[0]=="R" else tag[2:]
    if m==270:
        return r%6==(4 if tag[0]=="L" else 0)
    if m==112:
        if sub=="S":
            return r%2==1
        return r%16==(0 if sub[0]=="Q" else 2*int(sub[1]))
    if m==88 and sub[0]=="Q":
        return r%8==2*int(sub[1])
    return prev.allowed(m,r,code[:-1],u,c)


def position(z,t,j,k,params):
    a,b,c = prev.position(z,t,j,k,params[:-1])
    tag = params[-1]
    if tag[0]=="L":
        a += 200*(z==1 and j==int(tag[1]))
        sub = tag[2:]
    else:
        sub = tag[1:]
    if sub[0]=="Q":
        b += int(t%8==0)
        c += int(t%4==int(sub[1]))
    if sub[0]=="H":
        b += int(t%8==int(sub[1]))
    return a,b,c


def install():
    d.install()
    six.positions = position
    core.allowed = allowed


def test(tag,bounds,cut,path):
    code = code_for(tag)
    cert = json.load(gzip.open(path))
    keys = [k for k,v in cert if k[0]=="p"]
    req = [request(k,code,cut) for k in keys]
    jobs = {k:price(k) for k in set(req)}
    count,val = core.check(code,cut,None,cert,bounds,jobs)
    first.price.cache_clear()
    return tag,count,sum(g for z,(k,g) in req),val


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert {source(tag) for tag in tags}==set(here.glob("*.gz"))
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    print("case tests grouped margin")
    for tag in tags:
        row = test(tag,bounds,cut,source(tag))
        print(*row,flush=True)
        assert row[-1]>0
