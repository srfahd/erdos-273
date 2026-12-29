"""Exact tests at binary depth four for the full Q0 case of 333T."""

from functools import cache
from pathlib import Path
from math import gcd,lcm
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from six import check as prev

first,end,core,n,Q = prev.first,prev.end,prev.core,prev.n,prev.Q
profiles = {"S":16, **{f"Q{slot}":slot for slot in range(5)}}
cut = "333T"
ordinary = core.geometry


@cache
def geometry(z,l,u,cut):
    if l<=3:
        return ordinary(z,l,u,cut)
    assert l==4 and z in (0,1) and 0<=u<8
    shape,mods = core.domain(cut)[z]
    assert shape == ((128,)*81,5)
    fees = {}
    for m in mods:
        count = min(81,243//gcd(243,m))*min(16,256//gcd(256,m))
        fees[m] = core.up(Q(count,lcm(m,256*243)))
    return ((16,)*81,5),fees


def allowed(m,r,code,u,c):
    if m == 352 and code[14]!=99:
        return r%2==1 if code[14]==16 else r%16==2*code[14]
    if m in (108,162,486,96,192,256):
        return prev.prev.nominal(m,r,code[:7],None,c)
    return end.allowed(m,r,code[:14],u,c)


def positions(z,t,j,k,params):
    slot = params[0]
    q = t%8
    L = (208 + 240*(z==0) + (40+200*z)*(q%2) + 200*(q%4==1)
         + 200*(z==0 and j==0))
    b = int(q%2==0) + z*(1+(j%3==0)) + (q==0)
    c = 1+z+(q%4==0)+(t==slot)
    return L,b,c,0,0


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    bands,high,pure,credit = prev.one(z,l,u,caps,code[14:],0)
    if l==4:
        # The fast evaluator merges ranks 3 and >=4. Rank 3 is empty.
        shape = geometry(z,l,u,cut)[0]
        assert all(a>=4 for a,b in core.histogram(shape,core.A,core.J))
        bands = tuple(row[:2]+(row[3],)*2 for row in bands)
    return bands,high,pure,credit


def install():
    core.geometry = geometry
    prev.positions = positions
    core.factors = lambda z,l,u,caps,code: envelope(z,l,u,caps,code)[:3]
    core.allowed = allowed
    core.request = first.request


def code_for(tag):
    return (1,0,1,1,0,0,0,1,1,1,4,"R",0,"Q0",profiles[tag])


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
    assert set(profiles)=={p.stem for p in here.glob("*.gz")}
    print("case tests grouped base credit margin")
    for tag in profiles:
        verify(tag,bounds)
