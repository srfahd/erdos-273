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
from all296DV import intervals
from quarterDistinctV import audit as quarter
stats=Counter()


def placements():
    seen=set()
    for prefix in check.m.m.tags:
        if prefix[:4] not in {k[:4] for k in check.cases}:continue
        c={"B":0,"C":1}.get(prefix[1])
        orbit=set()
        for a in permutations(range(3)):
            if a[0]!=0 or (c is not None and a[c]!=c):continue
            for b in product(permutations(range(3)),repeat=3):
                if c is not None and b[c][0]:continue
                p=tuple(a[j%3]+3*b[j%3][j//3] for j in range(9))
                for tag in check.cases:
                    if tag[:4]!=prefix:continue
                    y,u,e,h,r=map(int,tag[4:])
                    for sw in (False,True):
                        def perm(t):return t^4 if sw and t%4==0 else t
                        assert perm(2)==2 and perm(1)==1 and perm(0)%4==0
                        orbit.add((p[y]%3,p[u],p[e]%3,h,perm(r)))
                    seen.add(tag)
        assert orbit=={(y,j,y,h,r) for y,j,h,r in product(range(3),range(9),range(2),range(0,8,2)) if j%3}
        stats['placements']+=len(orbit)
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    b+=int(x%6==4 and x%16==2*int(tag[-1]))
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


def run():
    intervals.verify_types()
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
                ok=check.m.m.allowed(n,x,code,None,check.cut)
                if n in (198,378):ok=x%6==4
                if n==396:ok=x%6==4 and x%4==2*int(tag[7])
                if n==462:ok=x%6==4
                if n==336:ok=x%6==4 and x%16==2*int(tag[-1])
                if n==400:ok=x%2==0
                if n==280:ok=x%4==0
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        expected.append((tag,len(keys)))
        stats['charges']+=intervals.audit(keys,code,check.allowed,check.position,(336,))
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
    print("increments",intervals.direct.cache_info().misses*len(check.types))
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        for k,n,b,c,t,g,v in rows:
            assert 0<=int(t)<=295 and int(g)>=0 and int(b)+int(c)+int(g)==int(v)>0
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
