"""A quarter for 210 or two quarters each for 150 and 210."""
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
dual="--both" in sys.argv
tags=base.tags if dual else tuple(bits+str(q) for bits in base.tags for q in (0,1,3 if bits[0]=="1" else 2))


def code_for(tag):
    return (*base.code_for(tag[:3]),4 if dual else int(tag[3]))


def allowed(m,r,code,u,c):
    if m==210:return r%6==4
    if m==150:return r%6==0
    return base.allowed(m,r,code[:-1],u,c)


def position(z,t,j,k,params):
    L,h,c=base.positions(z,t%8,params[:3])
    return L+40*(z==0 and not dual),h,(c,int(z==1 and t%4==params[3]))


@cache
def cell(z,caps,L,h,k):
    c,extra=k
    return base.single(0,caps,L,h,c,extra,0)


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    job=(core.geometry(z,l,u,c)[0],caps,tuple(order),b.envelope(z,l,u,caps,code)[0])
    return not dual and z==1 and (u-code[-1])%min(4,2**(l-1))!=0,job


@cache
def price(req):
    omit,job=req
    prices=core.task(job)
    return prices | {210:0} if omit else prices


def install():
    from row270 import sieve
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.mixed is core.mixed
    assert sieve.mixed is core.mixed
    assert core.mixed[150]==(1,1,2,0,0)
    assert core.mixed[210]==(1,1,1,1,0)
    if dual:
        core.mixed[150]=(2,1,2,0,0)
    core.mixed[210]=(2 if dual else 3,1,1,1,0)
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
    assert sys.argv[3] in ("--fast","--signed") and sys.argv[4:] in ([],["--both"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {p.stem for p in here.glob("???.gz" if dual else "????.gz")}==set(tags)
    print("case tests omissions base credit margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
