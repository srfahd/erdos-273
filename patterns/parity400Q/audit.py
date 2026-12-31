"""Audit all ternary placements, addresses, physical counts and coefficients."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import gcd
from itertools import permutations
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from thirdX import audit as right
from octQ0 import audit as octets
from small280V import audit as counts280
from even112DV import audit as previous
from quarterDistinctV import audit as quarter
stats=Counter()


def placements():
    seen=set()
    for prefix in check.m.tags:
        c={"B":0,"C":1}.get(prefix[1])
        orbit=set()
        for a in permutations(range(3)):
            if a[0]!=0 or (c is not None and a[c]!=c):continue
            for b in product(permutations(range(3)),repeat=3):
                if c is not None and b[c][0]:continue
                p=tuple(a[j%3]+3*b[j%3][j//3] for j in range(9))
                for tag in check.cases:
                    if tag[:4]!=prefix:continue
                    y,u,e,h=map(int,tag[4:])
                    orbit.add((p[y]%3,p[u],p[e]%3,h))
                    seen.add(tag)
        assert orbit==set(product(range(3),range(9),range(3),range(2)))
        stats['placements']+=len(orbit)
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,s,omit,True)
    return a,b,c,s,omit


@cache
def direct(z,caps,entry):
    a,b,c,s,omit=entry
    if not z:return previous.direct(z,caps,(a,b,c,s,omit,False))
    assert not omit and not s
    H,T,P=right.coefficients(1,caps,a,b,c,0,True)
    from fourOddDV.audit import saving
    credit=saving(caps,a,b,c)
    assert check.cell(z,caps,a-8,b,c,s,omit,True)==(H,T,P,credit)
    return H,dict(zip(octets.bits,T)),P,credit


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
    cells=octets.compare(z,l,u,caps,code)
    if z==1:
        lo,hi=check.t.envelope(z,l,u,caps,code)[0]
        assert all(0<=a<=b<=a+6*(b-a)<=1 for a,b in zip(lo,hi))
        if tag[1] in "DF":assert lo==hi
    return cells


@cache
def intervals(a,b,c,d,e,f):
    w=min(200,max(40,200+a-d))
    assert 7*(1000-e)>=2000 and a<=648 and d<=800
    B=lambda j:Q(max(0,(b+j)*1000-7*e),7*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    rate11,rate7=check.rates(a,b,c,d,e,f)
    edge=1000-max(d,a)
    from fourOddDV.audit import saving
    base=saving((d,e,f),a,b,c)
    for x,y,z,t in product(range(2),repeat=4):
        paid=Q()
        for right,length in ((40,40),(w,w-40),(200,200-w),(edge,edge-200)):
            g7=2*(right<=w)+z*(right<=40)
            g11=(1+x+y+t)*(right<=200)
            paid+=Q(length,1000-d)*(C(0)*B(g7)+B(0)*(C(g11)-C(0)))
        amount=base+(x+y+t)*rate11+z*rate7
        assert paid>=amount
        if x+y+t<=1:assert paid==amount
    return rate11,rate7


def prices(keys,code,tag):
    raw=Counter()
    for k,w in keys:
        _,z,l,u,d,e,f,order=k
        if z!=1:continue
        for x in range(4,864,6):
            if x%2**l!=2*u:continue
            a,b,c,s,omit=counts(1,x//2%16,x%27//3,tag)
            r11,r7=intervals(a,b,c,d,e,f)
            for n in check.labels:raw[n,x%gcd(n,144)]+=w*(r7 if n==1050 else r11)
    for n,row in check.fees(keys,code).items():
        for r,v in row.items():
            assert v*864==raw[n,r]
            stats['fees']+=1


def run():
    placements()
    check.install()
    octets.check=check.t
    octets.geometry=quarter.geometry
    octets.direct=direct
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                ok=check.m.allowed(n,x,code,None,check.cut)
                if n in (198,378):ok=x%6==4
                if n==396:ok=x%6==4 and x%4==2*int(tag[-1])
                if n==462:ok=x%6==4
                if n==280:ok=x%4==0
                if n==400:ok=x%2==1
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        expected.append((tag,len(keys)))
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
        prices(keys,code,tag)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    print("subsets",intervals.cache_info().misses*16)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(len(terms)==6 and sum(map(int,terms))==int(v)>0 for k,n,*terms,v in rows)
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
