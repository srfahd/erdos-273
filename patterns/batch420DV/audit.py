"""Reconstruct the physical marks and compare the old and new event bounds."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch420DV import export as check

base=check.base
m=check.m
bits=m.six.bits3


@cache
def physical(tag,z,t,j):
    classes={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
             60:(2,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),112:(2*int(tag[-1]),0),
             126:(0,1),150:(0,0),270:(0,0),70:(0,0),210:(0,1),330:(0,1)}
    if tag[1] in 'BC':classes[270]=(0,1+3*(tag[1]=='C'))
    active={n for n,(x,y) in classes.items()
            if (2*t-x)%gcd(32,n)==0 and (3*j+z-y)%gcd(27,n)==0}
    omitted=60 in active
    if omitted:active.remove(70)
    remove=set()
    if 270 in active:
        if tag[1]=='D' and 40 in active:remove={270}
        if tag[1]=='F' and 40 not in active:remove=active&{100,150}
    low=[gcd(n,385**3) for n in active-remove]
    assert low.count(35)==(0 if omitted else 1+z) and low.count(55)==z
    total=sum(1000//w for w in low if w in (5,25))
    credit=sum(1000//gcd(n,125) for n in remove)
    return total,low.count(7),low.count(11),credit,omitted


@cache
def marks(tag,z,t,j,q,i,r,h):
    # The address in the binary and ternary coordinates can be read
    # directly at the precision of the four additional moduli.
    x=2*t
    y=3*j+z
    def active(n,u,v):
        return (x-u)%gcd(n,32)==0 and (y-v)%gcd(n,27)==0
    a,b,c,s,omit=physical(tag,z,t,j)
    b+=active(336,2*i,1)
    first=int(active(280,2*q,0))
    second=int(active(420,r,r))
    # A rectangle present in region 0 is intentionally left unmarked.
    rectangle=int(active(462,h,h) and z==1)
    params=m.code_for(tag)[14:]
    previous=(a,b,c,s,omit,False,first)
    assert previous==base.position(z,t,j,0,((q,i),*params))
    expected=previous[:-1]+(first+second,rectangle)
    actual=check.position(z,t,j,0,((q,i,r,h),*params))
    assert expected==actual
    if h==5:assert actual==check.position(z,t,j,0,((q,i,r,0),*params))
    return expected,first


@cache
def coefficients(z,caps,a,b,c,p,rectangle):
    d,e,f=caps
    v,x,y=(Q(1000,prime*(1000-cap)) for prime,cap in zip((5,7,11),caps))
    assert 0<max(v,x,y)<1 and a<=640
    U=min(Q(1),Q(1000-a,1000-d))
    assert U>=v and (not z or 2*x<=1)
    def seven(i):return min(Q(1),x*(7-b-i))
    def eleven(i):return min(Q(1),y*(11-c-i))
    V,W=seven(0),eleven(0)
    common=1+z
    assert b+common<=6 and c+z<=10
    changes=[V-seven(common)]+[V-seven(1)]*min(p,6-b-common)
    D=sum(changes)
    F=W-eleven(z)
    lengths=[max(v/5,min(v,Q(a+200+160*j-d,1000-d))) for j in range(len(changes))]
    assert lengths==sorted(lengths) and V-D>=x and W-F>=y
    assert D<=V-seven(common+len(changes)-1)
    k0=kE=kL=cross=Q()
    if rectangle:
        assert z==1
        def penalty(i,j):
            missing7=max(0,Q(7*e,1000)-b-i)
            missing11=max(0,Q(11*f,1000)-c-j)
            return x*y*max(0,1-missing7-missing11)
        k0=penalty(0,0)
        kL=penalty(0,1)-k0
        remaining=(V-D)*(W-F)-k0-kL
        cross=min(D*F,remaining)
        kE=min(penalty(common,0)-k0,remaining-cross)
        assert min(k0,kL,cross,kE)>=0 and kE+cross<=remaining
        assert k0+kL+kE<=penalty(common,1)
    def nested(X,Y,Z):
        # The shorter events are placed inside the longer ones.
        value=(X-v)*Y*Z
        wall=v
        for width,dec in reversed(list(zip(lengths,changes))):
            value+=(wall-width)*Y*(Z-F)
            Y-=dec
            wall=width
        value+=wall*Y*(Z-F)
        loss=k0*X+kE*lengths[0]+kL*v
        if D:loss+=sum(width*dec*cross/D for width,dec in zip(lengths,changes))
        return max(Q(),value-loss)
    def high(i,j,k):
        X,Y,Z=U-v,V-x,W-y
        if not (i or j or k):
            return nested(X,Y,Z)/((1-v)*(1-x)*(1-y))
        if not (j or k):
            return max(Q(),Y*Z-k0)/((1-x)*(1-y))
        A,B,C=(1 if i else X),(1 if j else Y),(1 if k else Z)
        if not (i or j):
            A=A*B-sum(w*h for w,h in zip(lengths,changes))
            B=1
        if not (i or k):
            A=A*C-v*F
            C=1
        return max(Q(),A*B*C)/(1 if i else 1-v)/(1 if j else 1-x)/(1 if k else 1-y)
    return 1-U,tuple(high(*t) for t in bits),nested(U,V,W)


def run():
    originals=dict(m.weights())
    with gzip.open(base.here/"more.gz") as stream:other=json.load(stream)
    cells=Counter()
    events=Counter()
    tests=0
    for tag in check.first.tags:
        code=m.code_for(tag)
        key=tag.replace('C','B')
        certs=(originals[tag],other['p'][key],other['q'][key])
        keys=Counter(tuple(k[1:7]) for cert in certs for k,v in cert if k[0]=='p' and k[1]<2)
        for q,i,r,h in product((0,2),range(0,8,2),(0,4,10),(0,4,5)):
            if i==code[-4]:continue
            for (z,l,u,d,e,f),n in keys.items():
                tests+=n
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    args,first=marks(tag,z,t,j,q,i,r,h)
                    cells[z,(d,e,f),args,first]+=n
                    events[z,r,h,args[-2]-first,args[-1]]+=n
    effects=Counter()
    for (z,caps,args,first),n in cells.items():
        a,b,c,s,omit,large,p,rectangle=args
        old=base.cell(z,caps,*args[:-2],first)
        new=check.cell(z,caps,*args)
        assert old[0]==new[0] and old[3]==new[3]
        assert all(x<=y for x,y in zip(new[1],old[1])) and new[2]<=old[2]
        if first==p and not rectangle:assert old==new
        if z or p:
            assert not omit and not large
            assert new[:3]==coefficients(z,caps,a,b,c,p,rectangle)
        elif not z:assert new==old
        effects[p-first,rectangle,new!=old]+=n
    print('large tests',tests,'physical cells',sum(cells.values()),'unique',len(cells))
    print('region,420,462,mark,rectangle',sorted(events.items()))
    print('mark,rectangle,change',sorted(effects.items()))
    print('PASS')


if __name__=="__main__":
    run()
