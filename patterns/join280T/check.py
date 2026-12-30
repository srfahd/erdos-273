"""Use the two-digit column calculation on the quarter of 280."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from join420T import check as prior

from unionR1L.check import union
from row270 import sieve

first,code_for,raw=prior.first,prior.code_for,prior.raw
base,six,prev,cut=first.base,first.six,first.prev,first.cut
core=base.core
tags=('0009B', '0009F', '0019B', '0019F', '0209U', '0219U', '1009U', '1019U', '1209U', '1219U', '2000F', '2001F', '2009B', '2010F', '2011F', '2019B', '2209U', '2219U', '3009B', '3009F', '3010B', '3010F', '3011B', '3011F', '3209U', '3219U')


def spec(tag):
    return (*map(int,tag[:4]),tag[4])


def allowed(tag,m,r,code,u,c):
    q,t,d,h,w=spec(tag)
    if m==180:return r%12 not in (4,6)
    if m==88:return r%8==2*q
    if m==112:return r%16==2*t
    if m==280:return r%8==0
    if m==396 and h<2:return r%6==4 and r%4==2*h
    if m==240:return r%2==0 and not(r%6==0 and r%8==2)
    if m==336:return r%6==4 and r%4==0
    if m==462:return r%6==4
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    q,a,d,h,w=spec(params[3])
    b=min(4,b+int(t%8==a))
    c+=int(t%4==q)+int(z==1 and j%3==d)*(1+int(t%2==h))
    s=0
    if z==0 and j==0:
        if w=="F":s=40*int(t%4==3)
        if w=="B":s=160*int(t%4==1)
    return L,b,c,n,s


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    H,W,P,C=six.one(z,l,u,caps,code[7:],0 if z else 9)
    if l==4:H=tuple(row[:2]+(row[3],)*2 for row in H)
    return H,W,P,C


@cache
def cell(z,caps,a,b,c,n,s):
    u=a-s
    d=caps[0]
    H,F,P,C=raw(z,caps,u,b,c,n)
    if u>800:
        assert z==0 and n<=1 and b==0
        if u>=1000:F,P=(Q(),)*8,Q()
        else:P*=Q(1000-u,200)
    return H,F,P,C+Q(max(0,a-d)-max(0,u-d),1000-d)


def union_bands(z,d):
    v=Q(200,1000-d)
    def mass(a):
        return 1-Q(max(0,a-d),1000-d)
    line=[mass(208 if z else 448)]*8+[mass(208 if z else 648)]
    assert line==sorted(line,reverse=True)
    def bands(xs):
        return (xs[0],)*4,(sum(xs[3:])/6,)*4
    T=[min(U,2*v) for U in line]
    return bands([1-y for y in T]),bands([U-y for U,y in zip(line,T)])


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    req=prev.request(key,code,c)
    if z>=2 or l<3 or u%4!=0 or z==1 and (d>208 or not base.paired(e)):
        return req,None
    assert d<=(208 if z else 448)
    return req,union_bands(z,d)


def arrangement(req):
    (absent,depths,job),bands=req
    shape,caps,order,H=job
    assert bands and depths==(2,) and len(absent)==1
    assert all(a>=3 and b>=1 for (a,b),(n,_) in sieve.histogram(shape,sieve.A,sieve.J).items() if n)
    if absent==(210,):
        swap={280:210,210:280}
        head=()
    else:
        assert absent==(150,)
        swap={280:210,210:70,70:280}
        head=(10,250,70)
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
    grouped=sum(210 not in missing and base.paired(job[1][1]) and not contact for (missing,depth,job),contact in req)
    prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,grouped,sum(type(b) is tuple for req0,b in req),val,extra,val+extra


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
