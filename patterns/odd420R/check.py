"""The parity of 420 with 70 and 210 on a common digit in region 0."""

from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even210 import check as base

core=base.core
cuts=base.cuts
tags=base.tags
first=base.base.first


def allowed(m,r,code,u,c):
    if m==210 or m==150:
        return r%6==0
    if m==126:
        return r%6==4
    if m==420:
        return r%2==1
    return base.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c=base.positions(z,t%8,params)
    return L+40*(z==0),b+int(z==1 and j%3==0),c


@cache
def cell(z,caps,L,h,k):
    return base.single(1-z,caps,L,h,k,0,0)


def request(key,code,cut):
    job,strip,delta=first.prev.request(key,code,cut)
    assert not strip and not delta
    return job,key[1]==0 and 7*(1000-key[5])>=2000


def code_for(cut,tag):
    losses=tuple(81-len(core.domain(cut)[z][0][0]) for z in range(2))
    return (1,0,1,1,0,*losses,*map(int,tag))


def install():
    if "--paired" in sys.argv:
        from pairedFast import accel
        accel.install(first)
    base.base.positions=position
    base.base.prev.prev.cell=cell
    core.allowed=allowed
    core.factors=lambda z,l,u,caps,code:base.base.envelope(z,l,u,caps,code)[:3]
    core.request=request


def verify(cut,tag,cert,bounds):
    code=code_for(cut,tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={k:first.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*base.base.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    first.price.cache_clear()
    return cut,tag,count,sum(g for k,g in req),val,extra,val+extra


@cache
def setup():
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    return core.revised(note,update)


def source(cut):
    return here/(cut+".gz")


def replay(cut):
    bounds=setup()
    certs=json.load(gzip.open(source(cut)))
    assert set(certs)==set(tags)
    return [verify(cut,tag,certs[tag],bounds) for tag in tags]


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    assert {source(c) for c in cuts}==set(here.glob("*.gz"))
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        print("geometry case tests grouped base credit margin")
        for rows in pool.map(replay,cuts):
            for row in rows:
                print(*row,flush=True)
                assert row[-1]>0
