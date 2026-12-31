"""Independent CRT, interval, support and coverage checks."""
from collections import Counter
from functools import cache
from itertools import product,permutations
from math import gcd
from types import SimpleNamespace
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from end0BCDV import audit as previous
from small280V.audit import counts as original
from thirdX import audit as right
from octQ0 import audit as octets
Q=check.Q


def coverage():
    found=set()
    entries=0
    for d in "BC":
        c=int(d=="C")
        perms=[]
        for a in permutations(range(3)):
            if a[0]!=0 or a[c]!=c:continue
            for b in product(permutations(range(3)),repeat=3):
                if b[c][0]:continue
                perms.append(tuple(a[j%3]+3*b[j%3][j//3] for j in range(9)))
        assert len(perms)==(72 if c else 144)
        for q,i in ("00","02","10","30"):
            orbit={}
            for tag in check.raw:
                if tag[:4]!=q+d+"L"+i:continue
                y,u,e,h=map(int,tag[4:])
                for p in perms:orbit.setdefault((p[y]%3,p[u],p[e]%3,h),set()).add(tag)
            assert len(orbit)==162
            for key,images in orbit.items():
                assert images
                for tag in images:
                    y,u,e,h=map(int,tag[4:])
                    for r in range(32):
                        s="U"
                        if q=="3" and h:
                            if y!=e:s="A"
                            elif not u%3:
                                s="N"
                                if r%8==6:
                                    s="I"
                                    T=[v^(r^6) if v%8==6 else v for v in range(32)]
                                    assert T[r]==6 and sorted(T)==list(range(32))
                                    assert all(T[v]%n==T[v%n]%n for v in T for n in (2,4,8,16))
                                    assert T[2*int(i)]==2*int(i) and T[2]==2
                        found.add(tag+s)
                entries+=1
    assert found==set(check.cases)
    return entries


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=original(z,t,j,tag[:4])
    assert not s
    y,u,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*u)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    c+=int(tag[-1]=="I" and x%32==6)
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,0,omit,True)
    return a-8,b,c,omit


@cache
def intervals(a,b,c,d,e,f):
    w=min(200,max(40,200+a-d))
    assert 7*(1000-e)>=2000 and a<=648 and d<=800
    B=lambda j:Q(max(0,(b*7+j)*1000-49*e),49*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    fixed,(x,y,p,r,_)=check.rates(a,b,c,d,e,f)
    edge=1000-max(d,a)
    assert edge>=200
    prices=x,y,y,p,r
    for flags in product(range(2),repeat=5):
        h,i,j,k,l=flags
        real=Q()
        for v,length in ((40,40),(w,w-40),(200,200-w),(edge,edge-200)):
            z=14*(v<=w)+(h+l)*(v<=200)+7*k*(v<=40)
            y=(1+i+j)*(v<=200)
            gain=C(0)*B(z)+B(0)*(C(y)-C(0))
            real+=Q(length,1000-d)*gain
        estimate=fixed+sum(u*v for u,v in zip(flags,prices))
        assert real>=estimate
        if sum(flags)<=1:assert real==estimate
    return prices


def audit_fees(code,tag,keys):
    costs=Counter()
    for (_,z,l,r,d,e,f,order),w in keys:
        if z!=1:continue
        for x in range(4,864,6):
            if x%2**l!=2*r:continue
            a,b,c,omit=counts(1,x//2%16,x%27//3,tag)
            assert not omit
            for n,p in zip(check.labels,intervals(a+8,b,c,d,e,f)):
                costs[n,x%gcd(n,144)]+=w*p
    fees=check.reductions(keys,code)
    for n,row in fees.items():
        for r,p in row.items():
            direct=costs[n,r]
            if n==990 and r%6==4:
                direct=min(costs[n,y] for y in range(4,18,6))
            assert p*864==direct


@cache
def addresses(tag):
    code=check.code_for(tag)
    old=check.m.m0.code_for(tag[:4])
    total=0
    for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        for x in range(gcd(n,144)):
            ok=check.m.m0.allowed(n,x,old,None,check.cut)
            if n==240:ok=x%6==5
            if n==280 or n==400:ok=x%2==0
            if n==420:ok=x%12 in (0,4,10)
            if n in (198,330,378,462):ok=x%6==4
            if n==336:ok=x%12==4
            if n==396:ok=x%12==4+6*int(tag[7])
            if n==352 and tag[-1]=="N":ok=x%8!=6
            if n==352 and tag[-1]=="I":ok=x%16==6
            assert ok==check.allowed(n,x,code,None,check.cut)
            total+=1
    return total


def run():
    print("placements before refining 352",coverage())
    check.install()
    previous.check=check
    previous.counts=counts
    octets.check=check.t
    octets.geometry=previous.previous.previous.geometry
    octets.direct=right.direct
    right.check=SimpleNamespace(cell=lambda z,caps,a,b,c,o:check.cell(z,caps,a,b,c,0,o,True))
    expected=[]
    stats=Counter()
    for tag,cert in check.weights():
        code=check.code_for(tag)
        stats["addresses"]+=addresses(tag)
        stats[tag[-1]]+=1
        keys=[(k,w) for k,w in cert if k[0]=="p"]
        expected.append((tag,len(keys)))
        for (_,z,l,u,d,e,f,order),w in keys:
            stats["cells"]+=previous.compare(z,l,u,(d,e,f),tag)
        if tag[-1]!="U":audit_fees(code,tag,keys)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    print("interval subsets",intervals.cache_info().misses*32)
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(sum(map(int,x))==int(v)>0 for k,n,*x,v in rows)
        print(mode,min((int(v),k) for k,n,*x,v in rows))
    print("PASS")


if __name__=="__main__":run()
