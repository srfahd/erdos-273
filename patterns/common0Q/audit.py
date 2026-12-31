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
    assert set(check.raw)=={k for k in check.prev.cases
                            if k[0]+k[3] in ("00","02","30") and k[4]==k[6]=="0" and not int(k[5])%3}
    for tag in check.raw:
        for i,j in product(range(0,8,2),range(3)):
            # i is the eighth at 336 and j the third at 180 in R_0.
            stats['placements']+=1
            r='9'
            if tag[0]=='3' and tag[7]=='1':
                def perm(t):
                    return t^4 if t%4==2 and i==6 else t
                assert {perm(a) for a in range(8)}==set(range(8))
                assert perm(0)==0 and all(perm(a)%4==a%4 for a in range(8))
                r=str(perm(i))
            v=int(tag[1] in 'DF' and j!=0)
            def ternary(a):
                return (2*a)%3 if v and j==2 else (a+v-j)%3
            assert {ternary(a) for a in range(3)}==set(range(3))
            assert ternary(j)==v and (tag[1] not in 'DF' or ternary(0)==0)
            seen.add(tag+r+str(v))
    assert seen==set(check.cases) and len(seen)==56


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    if z and tag[8]!='9' and x%16==2*int(tag[8]):
        b+=int(b<5)
    if x%12==0 and x%9==3*int(tag[-1]):
        if a in (608,648):
            assert j==0 and tag[1] in 'DF' and (a==608)==(tag[1]=='F')
        else:
            assert a==448
            a+=200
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
                if n==396:ok=x%6==4 and x%4==2*int(tag[7])
                if n==462:ok=x%6==4
                if n==180:ok=x%6==0 and x%4==0
                if n==280:ok=x%4==0
                if n==336:
                    ok=x%12==4 and (tag[8]=='9' or x%16==2*int(tag[8]))
                if n==400:ok=x%2==0
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        omit=(336,) if tag[8]!='9' else ()
        assert omit==check.omitted(tag)
        stats['fees']+=intervals.audit(keys,code,check.allowed,check.position,omit)
        expected.append((tag,len(keys)))
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    stats['rates']=intervals.direct.cache_info().misses*len(intervals.check.types)
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(len(terms)==3 and sum(map(int,terms))==int(v)>0 for k,n,*terms,v in rows)
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
