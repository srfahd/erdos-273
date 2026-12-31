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
from inner180Q import audit as right
from octQ0 import audit as octets
from small280V import audit as counts280
from even112DV import audit as previous
from quarterDistinctV import audit as quarter
stats=Counter()


def placements():
    seen=set()
    for prefix in check.raw:
        for i,k,r in product(range(8),range(3),range(8)):
            # i and r are the eighths of 240 and 400.
            # k is the third of 180.
            def first(t):return t^4 if i>=5 and t%4==i%4 else t
            close=prefix in ('3DL01011','3FL01011') and first(i)==1
            def perm(t):
                v=first(t)
                if close and first(r)>=6 and v%4==first(r)%4:return v^4
                return v
            assert {perm(t) for t in range(8)}==set(range(8))
            assert all(perm(t)%4==t%4 for t in range(8))
            assert perm(0)==0
            tag=prefix+str(perm(i))+(str(perm(r)) if close else '9')
            seen.add(tag)
            selected={j for j in range(9) if j%3==k}
            if prefix[1] in 'DF':
                selected=set(sorted(selected-{0})[:2])
                assert len(selected)==2
            original=Counter()
            for j in range(9):
                row=[]
                for t in range(16):
                    a,b,c,u,omit=counts280.counts(0,t,j,prefix[:4])
                    if not t%2 and j in selected:
                        assert a==448
                        a+=200
                    row.append((a,b,c,u,omit))
                original[tuple(row)]+=1
            assert original==Counter(tuple(counts(0,t,j,tag) for t in range(16)) for j in range(9))
            stats['placements']+=1
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    if x%36==0 and (tag[1] in 'BC' or j):a+=200
    if x%6==4 and x%16==2*int(tag[8]) and a!=648:a+=200
    if x%6==4 and x%16==2*int(tag[9]):a+=40
    if z:assert a<=688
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
        if tag[1] in "DF":assert lo==hi
    return cells


def run():
    assert set(check.raw)=={k for k in check.prev.cases
                              if k[0]+k[3]=="30" and k[4]==k[6]!="0" and int(k[5])%3==0}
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
                if n==180:ok=x%6==0 and x%4==0
                if n==400:ok=x%2==0 and (tag[9]=='9' or x%16==2*int(tag[9]))
                if n==240:ok=x%6==4 and x%16==2*int(tag[8])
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
