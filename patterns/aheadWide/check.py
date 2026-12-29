"""The orientation, location and small-270 cases preceding R in 333T."""

from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from octQ0 import check as octets

core, first, prev, Q = octets.core, octets.first, octets.prev, octets.Q
cut = "333T"
names = ("000","001","010","011","100","101","111A","111B","S")


def code_for(tag):
    branch = 4 if tag=="S" else " ABC".index(tag[3:] or " ")
    bits = "111" if tag=="S" else tag[:3]
    return (1,0,1,1,0,0,0,*map(int,bits),branch,tag,0)


def allowed(m,r,code,u,c):
    if m in (108,162,486,96,192,256):
        return prev.prev.nominal(m,r,code[:7],None,c)
    return first.allowed(m,r,code,u,c)


def positions(z,t,j,k,params):
    s,h,p,branch = params
    q = t%8
    L = (200 + 240*(z==0) + 8*(branch>=2) + 40*(q%2==p)
         + 200*(q%4==s) + 200*z*(q%2==h))
    b = int(q%2==0) + z*(1+(branch>=3 and j%3==0))
    c = 1+z
    return L,b,c,0,0


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    bands,high,pure,credit = prev.one(z,l,u,caps,code[7:11],0)
    if l==4:
        shape = octets.geometry(z,l,u,cut)[0]
        assert all(a>=4 for a,b in core.histogram(shape,core.A,core.J))
        bands = tuple(row[:2]+(row[3],)*2 for row in bands)
    return bands,high,pure,credit


def install():
    core.geometry = octets.geometry
    prev.positions = positions
    core.factors = lambda z,l,u,caps,code: envelope(z,l,u,caps,code)[:3]
    core.allowed = allowed
    core.request = first.request


def verify(tag,bounds):
    code = code_for(tag)
    with gzip.open(here/(tag+".gz")) as stream:
        cert = json.load(stream)
    keys = [(k,v) for k,v in cert if k[0]=="p"]
    req = [first.request(k,code,cut) for k,v in keys]
    jobs = {k:first.price(k) for k in set(req)}
    count,old = core.check(code,cut,None,cert,bounds,jobs)
    weight = sum(v for k,v in keys)
    credit = sum(v*envelope(z,l,u,(d,e,f),code)[3]
                 for (_,z,l,u,d,e,f,order),v in keys)
    extra = credit*10**15//weight
    print(tag,count,sum(g for k,g in req),old,extra,old+extra,flush=True)
    assert old+extra > 0
    first.price.cache_clear()


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds = core.revised(note,update)
    install()
    assert set(names)=={p.stem for p in here.glob("*.gz")}
    print("case tests grouped base credit margin")
    for tag in names:
        verify(tag,bounds)
