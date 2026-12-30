"""Locate 240 using a common third at 7 and another at 11."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left126T import check as first
base,six,prev,cut=first.base,first.six,first.prev,first.cut
core,code_for,raw=first.core,first.code_for,first.raw
cell,request,price=first.cell,first.prev336.request,first.prev336.price
tags=('4D089399', '1D189399', '1D389399', '0D180099', '0D180199', '0D181099', '0D181199', '0D389399', '3D309099', '3D309199', '3D109099', '3D100199', '3D101199', '4F089399', '1F189399', '1F389399', '0F180099', '0F100199', '0F120199', '0F181099', '0F181199', '0F380099', '0F380199', '0F381099', '0F381199', '3F309099', '3F309199', '3F100099', '3F100199', '3F101099', '3F101109', '3F101120', '3F101122', '3F101140', '3F101142')


def allowed(tag,m,r,code,u,c):
    if m==280 and tag[-1]!="9":return r%8==2*int(tag[-1])
    if m==88 and tag[0]=="4":return r%2==0
    if m==240:return r%6==4 and r%16==2*int(tag[2])
    return first.allowed(tag[:2]+tag[3:7],m,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[3]
    short=params[:3]+(tag[:2]+tag[3:7],)+params[-2:]
    L,b,c,n,s=first.position(z,t,j,k,short)
    n=min(6-b,n+int(t%4==int(tag[-1])))
    return L+200*int(z==1 and t%8==int(tag[2])),b,c,n,s


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    bands,H,P,C=six.one(z,l,u,caps,code[7:],0 if z else 9)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    return bands,H,P,C


def install():
    first.prev336.install()
    six.positions=position
    prev.b.envelope=envelope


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
