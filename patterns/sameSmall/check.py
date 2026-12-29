"""Positions of 250 and 270 when 126 misses region 1."""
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

core,lost=base.core,base.base
first=lost.first
cut="555T"
tags=tuple(bits+kind for bits in base.tags for kind in "XSZ")


def code_for(tag):
    return (*base.code_for(tag[:3]),tag[-1])


def allowed(m,r,code,u,c):
    kind=code[-1]
    if m==150:return r%6==0
    if m==210:return r%6==4
    if m==126:return r%6!=4
    if m==280:return r%2==0
    if m==420:return r%6 in (0,4)
    if m==250:return r%2==int(kind=="X")
    if m==270:
        if kind=="S":return r%2==1
        if kind=="Z":return r%6==4
    return base.allowed(m,r,code[:-1],u,c)


def position(z,t,j,k,params):
    L,b,c=base.positions(z,t%8,params[:3])
    kind=params[-1]
    return L+40*(z==0)+8*(kind!="X")+200*(kind=="Z" and z==1 and j==0),b,c


def install():
    if "--paired" in sys.argv:
        from pairedFast import accel
        accel.install(first)
    lost.positions=position
    lost.prev.prev.cell=lambda z,caps,L,b,c:base.single(z,caps,L,b,c,0,0)
    core.allowed=allowed
    core.factors=lambda z,l,u,caps,code:lost.envelope(z,l,u,caps,code)[:3]
    core.request=first.request


def verify(tag,cert,bounds):
    code=code_for(tag)
    req=[first.request(k,code,cut) for k,v in cert if k[0]=="p"]
    jobs={k:first.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    first.price.cache_clear()
    return count,sum(g for k,g in req),val


def certs():
    data=json.load(gzip.open(here/(cut+".gz")))
    assert set(data)==set(tags)
    return data


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    print("geometry case tests grouped margin")
    data=certs()
    for tag in tags:
        if "--minimum" in sys.argv and tag!="010Z":continue
        row=verify(tag,data[tag],bounds)
        print(cut,tag,*row,flush=True)
        assert row[-1]>0
