"""Test simultaneous agreement of 150 and 270 with 100 at 5."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low112T import check as first
base,prev,six,cut=first.base,first.prev,first.six,first.cut
from fractions import Fraction as Q
from functools import cache
from opp336T import check as trim
core=base.core
raw=first.raw
from region240T.check import envelope
tags=(
    "0C0089",
    "0C0180",
    "0C0101",
    "0C0121",
    "0C0141",
    "0C0183",
    "0C0184",
    "0C0185",
    "0C0187",
    "0C1089",
    "0C1180",
    "0C1101",
    "0C1121",
    "0C1141",
    "0C1183",
    "0C1184",
    "0C1185",
    "0C1187",
    "1C0089",
    "1C0189",
    "1C1089",
    "1C1189",
    "2C0089",
    "2C0180",
    "2C0101",
    "2C0121",
    "2C0141",
    "2C0183",
    "2C0184",
    "2C0185",
    "2C0187",
    "2C1089",
    "2C1109",
    "2C1129",
    "2C1149",
    "3C0089",
    "3C0189",
    "3C1089",
    "3C1180",
    "3C1101",
    "3C1121",
    "3C1141",
    "3C1183",
    "3C1184",
    "3C1185",
    "3C1107",
    "3C1127",
    "3C1147",
)


def fields(tag):
    return (*map(int,tag[:1]+tag[2:5]),tag[-1])


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,h,d,i,x=fields(tag)
    if m==180:
        if x=="7":return r%2==1
        if x in "345":return r%12==10
        if x in "01":return r%12==0
        return r%12 not in (4,6)
    if m==240:return r%6==0 and r%16==0
    if m==88:return r%8==2*q
    if m==112:return r%4==0 if i==8 else r%16==2*i
    if m==336:return r%12==4
    if m==462:return r%6==4
    if m==280:return r%4==0
    if m==396:return r%6==4 and (h==9 or r%4==2*h)
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    tag=params[3]
    q,h,d,i,x=fields(tag)
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    X=z==0 and t%8==0
    Y=z==0 and j==0
    L+=200*X
    if x in "01" and z==0 and t%2==0 and j%3==int(x):
        L+=200
    if x in "345" and z==1 and t%2==1 and j%3==int(x)-3:
        L+=200
    if z==1 and j%3==d:
        c+=1+int(t%2==h)
    c+=int(t%4==q)
    b=min(4,b+int(t%8==i))
    n-=int(z==0 and t%4==3)
    s=40*int(Y and t%4!=1)+40*int(Y and t%4==3)
    return L,b,c,n,s


@cache
def cell(z,caps,a,b,c,n,s):
    u=a-s
    d=caps[0]
    H,F,P,C=raw(z,caps,u,b,c,n)
    if u>800:
        assert z==0 and n+b<=6
        if u>=1000:
            F,P=(Q(),)*8,Q()
        else:
            P*=Q(1000-u,200)
    return H,F,P,C+Q(max(0,a-d)-max(0,u-d),1000-d)


request,price=trim.request,trim.price


def install():
    first.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        base.core.task=accelerate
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
