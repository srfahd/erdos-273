"""One compulsory column on two different rows with a second column on one of them."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low112T import check as first
from left180T.check import code_for
from thirds420.check import envelope
from unionR1L.check import union
from row270 import sieve

base,six,prev,cut=first.base,first.six,first.prev,first.cut
core=base.core
tags=("00","11")
cell,raw=first.cell,first.raw


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m in (112,280):return r%4==0
    if m==420:return r%12==(0 if tag=="00" else 10)
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    return first.position(z,t,j,k,params[:3]+params[-2:])


def union_bands(z,l,u,d):
    v=Q(200,1000-d)
    if z==0:
        assert d==248 and l==2 and u==0
        plus=((1-2*v,)*4,(1-Q(392,1000-d),)*4)
        plain=((Q(152,1000-d),)*4,(Q(152*5,6*(1000-d)),)*4)
    else:
        assert d==208 and l>=2 and u%2==1
        plus=((1-2*v,)*4,)*2
        small,large=Q(152,1000-d),Q(352,1000-d)
        band=(small,small,large,large) if l==2 else ((small if u%4==1 else large),)*4
        plain=(band,)*2
    return plus,plain


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    req=prev.request(key,code,c)
    if z>=2 or (z,u%2)!=tuple(map(int,code[10])):return (req,None)
    assert l>=2 and (z==0 or base.paired(e))
    return req,union_bands(z,l,u,d)


def arrangement(req):
    (absent,depths,job),bands=req
    shape,caps,order,H=job
    assert bands and depths==(2,) and len(absent)==1
    assert all(a>=2 and b>=1 for (a,b),(n,_) in sieve.histogram(shape,sieve.A,sieve.J).items() if n)
    if absent==(210,):
        swap={420:210,210:420}
        head=()
    else:
        assert absent==(150,)
        swap={420:210,210:70,70:420}
        head=(10,250,100,70)
    forward=lambda m:swap.get(m,m)
    perm=tuple(map(forward,head+tuple(m for m in order if m not in head)))
    return ((shape,caps,perm,H),0,Q(),bands),forward


def price(req):
    if req[1] is None:return base.price(req[0])
    job,forward=arrangement(req)
    row=union(job)
    absent=req[0][0]
    return {m:0 if m in absent else row[forward(m)] for m in row}


def install():
    first.install()
    six.positions=position
    core.request=request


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
    grouped=sum(210 not in missing and base.paired(job[1][1]) and not contact for (missing,depth,job),contact in req)
    prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,grouped,sum(b is not None for req0,b in req),val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    cert=base.certificates(here,tags)
    print("case tests grouped unions base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
