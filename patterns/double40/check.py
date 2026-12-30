"""Omit both shorter traces where 40 is active."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from anchor02 import check as base
from halves02.check import bound
from spot40.check import verify

prev,core,six=base.prev,base.core,base.six
cut=base.cut
tags=("000","010","101","111")
allowed=prev.allowed


def code_for(tag):
    return prev.code_for(tag+("-123-0123" if tag[0]=="0" else "-023-0123"))


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params)
    assert params[0]==params[2]
    return L-40*(t%4==params[0]),b,c,1+e


def cell(z,caps,a,b,c,n):
    return bound(0,caps,a,b,c,n,False)


def request(key,code,c):
    _,z,l,u=key[:4]
    absent,depths,job=prev.request(key,code,c)
    drop=z<2 and (code[7]+2-u)%min(4,2**(l-1))!=0
    if drop:
        shape,caps,order,bands=job
        job=shape,caps,tuple(m for m in order if m!=100)+(100,),bands
    return z<2,drop,(absent,depths,job)


def price(req):
    short,drop,row=req
    old=core.mixed[100]
    assert old==(2,0,2,0,0)
    if short:
        core.mixed[100]=(3,*old[1:])
    try:
        vals=prev.prev.price(row)
    finally:
        prev.prev.price.cache_clear()
        core.mixed[100]=old
    return vals | {100:0} if drop else vals


def install():
    base.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def run(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    return tag,count,val,extra,val+extra


if __name__=="__main__":
    verify(sys.modules[__name__])
