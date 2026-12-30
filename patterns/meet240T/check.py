"""The digit of 240 when 270 has the digit of 40."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low112T import check as first
from left126T import check as std
from opp336T import check as trim
base,six,prev,cut=first.base,first.six,first.prev,first.cut
core,code_for,raw=std.core,std.code_for,std.raw
request,price=trim.request,trim.price
tags=('0D008', '0D108', '0D010', '0D012', '0D014', '0D118', '0F908', '0F018', '0F118', '1D938', '1F938', '2D008', '2D108', '2D010', '2D012', '2D014', '2D118', '2F908', '2F018', '2F118', '3D008', '3D108', '3D018', '3D110', '3D112', '3D114', '3F008', '3F108', '3F018', '3F118')


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m==88:return r%8==2*int(tag[0])
    if m==112:return r%4==0 if tag[4]=="8" else r%16==2*int(tag[4])
    if m==240:return r%6==0 and r%16==0
    if m==280:return r%4==0
    if m==336:return r%12==4
    if m==462:return r%6==4
    if m==396:return r%6==4 and (tag[2]=="9" or r%4==2*int(tag[2]))
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    q,h,d,x=map(int,tag[:1]+tag[2:5])
    X=z==0 and t%8==0
    Y=z==0 and j==0
    L+=200*X
    b=min(4,b+int(t%8==x))
    c+=int(t%4==q)+int(z==1 and j%3==d)*(1+int(t%2==h))
    n-=int(z==0 and t%4==3)
    s=160*int(Y and t%4==1)
    if X:s+=200*Y if tag[1]=="D" else 40
    return L,b,c,n,s


@cache
def cell(z,caps,a,b,c,n,s):
    u=a-s
    d=caps[0]
    H,F,P,C=raw(z,caps,u,b,c,n)
    if u>800:
        assert z==0 and u in (808,848,888) and n<=1
        P*=Q(1000-u,200)
    return H,F,P,C+Q(max(0,a-d)-max(0,u-d),1000-d)


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    bands,H,P,C=six.one(z,l,u,caps,code[7:],0 if z else 9)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    return bands,H,P,C


def install():
    trim.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    six.positions=position
    six.cell=cell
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
