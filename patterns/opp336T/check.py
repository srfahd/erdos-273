"""Exclude the half of 60 at 336 by dropping 70 on quarter three."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left462T import check as first
from finish240T import check as trim
base,six,prev,cut=first.base,first.six,first.prev,first.cut
core,code_for,raw=base.core,first.code_for,first.raw
tags=tuple(f"{r}{d}{v}" for r in range(4) for d in "DF" for v in (1,3))


def allowed(tag,m,r,code,u,c):
    if m==112:return r%16==0
    if m==462:return r%6==4
    if m==336:return r%6==4 and r%16==2*int(tag[2])
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n,s=first.position(z,t,j,k,params)
    tag=params[3]
    b+=int(tag[0]!="3" and t%8==0)+int(z==1 and t%8==int(tag[2]))
    if z==0 and t%4==3:n-=1
    return L,min(4,b),c,n,s


@cache
def cell(z,caps,a,b,c,n,s):
    u=a-s
    if s:assert u>=800
    H,F,P,C=raw(z,caps,u,b,c,n)
    if u>800:
        assert z==0 and n<=1 and not b and u in (848,888,1048)
        if u>=1000:
            F,P=(Q(),)*8,Q()
        else:
            P*=Q(1000-u,200)
    return H,F,P,C+Q(s,1000-caps[0])


def request(key,code,c):
    if tuple(key[1:3])==(0,1):return (1,),prev.request(key,code,c)
    return trim.request(key,code,c)


price=trim.price


def install():
    first.install()
    six.positions=position
    six.cell=cell
    core.request=request


def run(tag,cert,bounds):
    code=code_for(tag)
    core.allowed=lambda m,r,x,u,c:allowed(tag,m,r,x,u,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    grouped=sum(210 not in missing and base.paired(job[1][1]) for _,(missing,depth,job) in req)
    prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,grouped,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    cert=base.certificates(here,tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
