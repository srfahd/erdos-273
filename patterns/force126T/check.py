"""Remaining common-digit comparisons for 126 outside region 1."""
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
free={"000","001","100","110"}
tags=tuple(bits+r for bits in base.tags
           for r in ("x" if bits in free else ("013" if bits[0]=="1" else "012")))


def code_for(tag):
    s,h,p=map(int,tag[:3])
    return s,h,p,1,0,0,0,s,h,p,4 if tag[-1]=="x" else int(tag[-1])


def allowed(m,r,code,u,c):
    if m in (150,270):return r%6==0
    if m==210:return r%6==4
    if m==126:return r%6!=4
    if m in (250,280):return r%2==0
    if m==420:return r%6 in (0,4)
    if m==88 and code[-1]!=4:return r%8==2*code[-1]
    return base.allowed(m,r,code[:-1],u,c)


def position(z,t,j,k,params):
    L,b,c=base.positions(z,t%8,params[:3])
    return L+8+40*(z==0)+200*(z==0 and j==0),b,c+(t%4==params[3])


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
    # The overlap allowance in core.check includes any excess over 1.
    first.price.cache_clear()
    return count,sum(g for k,g in req),val


def cert(tag):
    return json.load(gzip.open(here/(tag+".gz")))


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {f.stem for f in here.glob("*.gz")}==set(tags)
    print("case tests grouped margin")
    for tag in tags:
        if "--minimum" in sys.argv and tag!="1010":continue
        row=verify(tag,cert(tag),bounds)
        print(tag,*row,flush=True)
        assert row[-1]>0
