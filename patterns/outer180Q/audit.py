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
    for prefix in check.raw:
        special=prefix in ('3BL01011','3BL01311','3CL01011','3CL02021','3DL01011','3FL01011')
        for t,j in product(range(8),range(3)):
            if not special:code='R'
            elif not t%2:code='H'
            else:
                def perm(a):return a^4 if t>=5 and a%4==t%4 else a
                assert {perm(a) for a in range(8)}==set(range(8))
                assert perm(0)==0 and all(perm(a)%4==a%4 for a in range(8))
                code=str(perm(t))
            seen.add(prefix+code+str(j))
            stats['placements']+=1
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    if z:
        if x%4==2 and x%9==1+3*int(tag[-1]) and a!=648:a+=200
        if tag[8].isdigit() and x%16==2*int(tag[8]) and a!=648:a+=40
        assert a<=648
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
        assert all(0<=a<=b<=1 for a,b in zip(lo,hi))
        assert tag[4]==tag[6] and tag[5] in "03"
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
                if n==280:ok=x%4==0
                if n==336:ok=x%12==4
                if n==180:ok=x%6==4 and x%4==2
                if n==352:ok=x%8!=6
                if n==400:ok=x%2==0
                if n==400 and tag[8]!='R':
                    ok=x%4==0 if tag[8]=='H' else x%16==2*int(tag[8])
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        stats['fees']+=intervals.audit(keys,code,check.allowed,check.position)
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
