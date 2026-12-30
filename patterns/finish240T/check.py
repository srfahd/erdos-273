"""Simultaneous thirds and the eighth of 240 in quarter three."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from omit240T import check as first
base,six,prev,core,cut=first.base,first.six,first.prev,first.core,first.cut
from halves02.check import bound
tags=('0009', '0010', '0030', '0109', '0110', '0130', '1009', '1010', '1030', '1109', '1110', '113000', '113002', '113004', '113020', '113022', '113026')


def code_for(tag):
    return first.code_for(tag)


def choices(tag):
    return tuple(map(int,tag if len(tag)==6 else tag+"89"))


def allowed(tag,m,r,code,u,c):
    h,d,q,s,t,v=choices(tag)
    if m==180:return r%12==0
    if m==240:return r%6==0 and r%16==6
    if m==396:return r%6==4 and r%4==2*h
    if m==88:return r%8==2*q
    if m==280:return r%4==0 if s==9 else r%8==2*s
    if m==112:return r%4==0 if t==8 else r%16==2*t
    if m==336:return r%6==4 and (v==9 or r%16==2*v)
    if m in (250,420):return r%2==0
    if m in (198,270,330,378,462):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    h,d,q,s,u,v=choices(params[3])
    X=z==0 and t%2==0 and j%3==0
    Y=z==0 and t%8==3
    a=L+8+200*X+200*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)+int(t%8==u)+int(z==1 and t%8==v)
    b=min(4,b)
    c+=int(t%4==q)+int(z==1 and j%3==d)*(1+int(t%2==h))
    keep=z==1 or t%4!=3
    n=min(6-b,keep+e+int(t%4==s))
    return a,b,c,n


@cache
def cell(z,caps,a,b,c,n):
    H,F,P,C=bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if a>800:
        assert z==0 and a in (848,888) and n<=1 and not b
        P*=Q(1000-a,200)
    return H,F,P,C


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    ks=(0,3,9,18) if code[10][1]=="1" else (0,3,9)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def request(key,code,c):
    _,z,l,u=key[:4]
    if z==0:
        assert l>=2
        if u%2==0:return (1,),prev.request(key,code,c)
    return first.request(key,code,c)


price=first.price


def install():
    first.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope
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
