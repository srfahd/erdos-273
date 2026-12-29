"""A single lift of 150 to 600, keeping both 70 and 210."""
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

core,b=base.core,base.base
cut="555T"
tags=tuple(bits+str(q) for bits in base.tags for q in (0,1,3 if bits[0]=="1" else 2))


def code_for(tag):
    return (*base.code_for(tag[:3]),int(tag[3]))


def allowed(m,r,code,u,c):
    if m==210:return r%6==4
    if m==150:return r%6==0
    return base.allowed(m,r,code[:-1],u,c)


def position(z,t,j,k,params):
    L,h,c=base.positions(z,t%8,params[:3])
    return L+40*(z==0 and t%4==params[3]),h,c


@cache
def cell(z,caps,L,h,k):
    return base.single(0,caps,L,h,k,z,0)


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    job=(core.geometry(z,l,u,c)[0],caps,tuple(order),b.envelope(z,l,u,caps,code)[0])
    return z==0 and (u-code[-1])%min(4,2**(l-1))!=0,job


@cache
def price(req):
    omit,job=req
    prices=core.task(job)
    return prices | {150:0} if omit else prices


def install():
    from row270 import sieve
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.mixed is core.mixed
    assert sieve.mixed is core.mixed
    assert core.mixed[150]==(1,1,2,0,0)
    core.mixed[150]=(3,1,2,0,0)
    b.positions=position
    b.prev.prev.cell=cell
    core.geometry=b.geometry
    core.factors=lambda z,l,u,caps,code:b.envelope(z,l,u,caps,code)[:3]
    core.allowed=allowed
    core.request=request


def test(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={k:price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    price.cache_clear()
    return tag,count,sum(omit for omit,job in req),val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {p.stem for p in here.glob("*.gz")}==set(tags)
    print("case tests omissions base credit margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
