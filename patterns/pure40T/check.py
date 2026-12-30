"""Compare four remaining assignments of the digits of 150, 240 and 270."""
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
from columns280T import prices
from events280T.check import bound
from omit240T.check import price as shorten

tags=(
    "0D018992",
    "0D118992",
    "0D908992",
    "0F008992",
    "0F010292",
    "0F012292",
    "0F014292",
    "0F018092",
    "0F108992",
    "0F118092",
    "0F118292",
    "0G008992",
    "0G010292",
    "0G012292",
    "0G014292",
    "0G018092",
    "0G108992",
    "0G118092",
    "0G118292",
    "0H008992",
    "0H018992",
    "0H108992",
    "0H118992",
    "1D018992",
    "1D118992",
    "1D908992",
    "1F018992",
    "1F118992",
    "1F908992",
    "1G018992",
    "1G118992",
    "1G908992",
    "1H018992",
    "1H118992",
    "1H908992",
    "2D018992",
    "2D118992",
    "2D908992",
    "2F008992",
    "2F010092",
    "2F010292",
    "2F012092",
    "2F012292",
    "2F014092",
    "2F014292",
    "2F108992",
    "2F110092",
    "2F110292",
    "2F112092",
    "2F112292",
    "2F114092",
    "2F114292",
    "2G008992",
    "2G010292",
    "2G012292",
    "2G014292",
    "2G018092",
    "2G108992",
    "2G110292",
    "2G112292",
    "2G114292",
    "2G118092",
    "2H008992",
    "2H018092",
    "2H018292",
    "2H108992",
    "2H118992",
    "3D018992",
    "3D118992",
    "3D908992",
    "3F008992",
    "3F018092",
    "3F018292",
    "3F108992",
    "3F110092",
    "3F110292",
    "3F112092",
    "3F112292",
    "3F114092",
    "3F114292",
    "3G008992",
    "3G018092",
    "3G018292",
    "3G108992",
    "3G110200",
    "3G110210",
    "3G110211",
    "3G112200",
    "3G112210",
    "3G112211",
    "3G114200",
    "3G114210",
    "3G114211",
    "3G118092",
    "3H008992",
    "3H018992",
    "3H108992",
    "3H118092",
    "3H118292",
)


def fields(tag):
    return (*map(int,tag[:1]+tag[2:]),)


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,h,d,i,w,a,y=fields(tag)
    if m==180:return r%12 not in (4,6)
    if m==240:return r%6==0 and r%16==0
    if m==88:return r%8==2*q
    if m==112:return r%4==0 if i==8 else r%16==2*i
    if m==336:return r%12==4
    if m==462:return r%6==4
    if m==280:return r%4==0 if w==9 else r%8==2*w
    if m==396:return r%6==4 and (h==9 or r%4==2*h)
    if m==420 and a<2:return r%6==4*a and r%4==2*y
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def grouping(tag,z,l,u,e):
    if z>1 or 7*(1000-e)<2000:return ()
    if z==0 and tag[1] in "GH" and u==0:return ()
    q,h,d,i,w,a,y=fields(tag)
    cols=[70]
    if z==1:cols.append(210)
    if l>=2 and z==a and u%2==y and (z==0 or y==1):cols.append(420)
    if l>=3 and u%4==w:cols.append(280)
    return tuple(cols[:7*(1000-e)//1000]) if len(cols)>=2 else ()


def position(z,t,j,k,params):
    tag,g=params[3:5]
    q,h,d,i,w,a,y=fields(tag)
    L,b,c,n=first.position(z,t,j,0,params[:3]+params[-2:])
    X=z==0 and t%8==0
    Y=z==0 and j==0
    L+=200*X
    if z==1 and j%3==d:
        c+=1+int(t%2==h)
    c+=int(t%4==q)
    b=min(4,b+int(t%8==i))
    if z==0 and (t%4==3 or (t%4==1 and tag[1]!="H") or (X and tag[1] in "GH")):
        n-=1
    n=min(6-b,n+int(t%4==w)+int((z,t%2)==(a,y)))
    if tag[1]=="H":
        s=160*int(Y and t%4==1)
    else:
        s=40*int(Y and t%4==3)
        if tag[1]=="D":s+=40*int(X)
        if tag[1]=="F":s+=200*int(X and Y)
    return L,b,c,n,s,g


@cache
def cell(z,caps,a,b,c,n,s,g):
    u=a-s
    d=caps[0]
    H,F,P,C=bound(z,caps,u,b,c,n,g)
    if u>800:
        assert z==0 and n+b<=6
        if u>=1000:
            F,P=(Q(),)*8,Q()
        else:
            P*=Q(1000-u,200)
    return H,F,P,C+Q(max(0,a-d)-max(0,u-d),1000-d)


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    g=len(grouping(code[10],z,l,u,caps[1]))
    params=code[7:11]+(g,)+code[-2:]
    B,H,P,C=six.one(z,l,u,caps,params,0)
    if l==4:B=tuple(row[:2]+(row[3],)*2 for row in B)
    return B,H,P,C


def request(key,code,c):
    _,z,l,u,d,e=key[:6]
    tag=code[10]
    group=grouping(tag,z,l,u,e)
    row=prev.request(key,code,c)
    levels=(1,)
    if z==0 and l>=2:
        if u%2:
            if tag[1]=="H":levels=trim.request(key,code,c)[0]
            else:levels=()
        elif tag[1] in "GH" and u==0:
            levels={2:(2,3),3:(4,),4:()}[l]
    if not levels:
        missing,depths,(shape,caps,order,bands)=row
        perm=tuple(m for m in order if m!=70)+(70,)
        row=missing,depths,(shape,caps,perm,bands)
    if group:assert levels==(1,)
    return group,levels,row


def price(req):
    group,levels,row=req
    if group:return prices.price(row,group)
    return shorten((levels,row))


def install():
    first.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        base.core.task=accelerate
    six.positions=position
    six.cell=cell
    core.request=request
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
    grouped=sum(bool(group) for group,levels,row in req)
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
