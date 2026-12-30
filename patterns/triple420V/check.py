"""Exclude the digit of 70 at 420 on the half of 28 in region 1."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low600V import check as ref
base,core,prev,cut=ref.base,ref.core,ref.prev,ref.cut
envelope=ref.envelope

from functools import cache
from events280T.check import bound
from columns280T.prices import price as grouped_price
code_for=ref.code_for


def choices(a,q,p):
    if q!=3:return ("89",)
    return ("80","01")+(("21",) if a=="013" else ())


tags=tuple(f"{a}-{q}-{p}{v}" for a in ("012","013") for q in range(4)
           if (a,q)!=("012",2) for p in "DF" for v in choices(a,q,p))


def allowed(tag,m,r,code,u,c):
    if m==420:return r%12==4
    if m==600:return r%6 in (0,4)
    if m==280 or (m==112 and code[12]==8):return r%4==0
    return ref.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,n,s=ref.position(z,t,j,k,params)
    extra=z==1 and t%2==0
    return a,b,c,min(n+extra,6-b),s,extra


def group(z,extra,e):
    if z!=1 or not base.paired(e):return ()
    if extra and 7*(1000-e)>=3000:return (70,210,420)
    return (70,210)


@cache
def cell(z,caps,a,b,c,n,s,extra):
    if not z:return ref.cell(z,caps,a,b,c,n,s)
    assert z==1 and s==0 and a<=800
    return bound(z,caps,a,b,c,n,len(group(z,extra,caps[1])))


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    assert z!=1 or l>=2
    g=group(z,u%2==0,e)
    return g,ref.request(key,code,c)


def price(req):
    g,r=req
    if len(g)==3:
        assert r[0]==(1,)
        return grouped_price(r[1],g)
    return ref.price(r)


def install():
    ref.install()
    ref.six.positions=position
    ref.six.cell=cell
    core.request=request


def certificates():
    return base.certificates(here,tags)


def run(tag,cert,bounds):
    code=code_for(tag)
    core.allowed=lambda m,r,x,u,c:allowed(tag,m,r,x,u,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    grouped=sum(bool(g) for g,_ in req)
    prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,grouped,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    cert=certificates()
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
