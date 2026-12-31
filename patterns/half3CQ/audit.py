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
    assert set(check.raw)=={'3CL0'+y+'0'+y+'0' for y in '12'}
    seen=set()
    for tag in check.raw:
        for r,v,k in product(range(8),range(3,16,4),range(3)):
            # r is the eighth of 400, v the sixteenth of 352, k the third of 180.
            stats['placements']+=1
            def perm(t):
                w=t
                if r>=5 and r%4==t%4:w^=4
                if r%4==1 and v%8==7 and t%4==3:w^=4
                if v>=8:w^=8
                return w
            assert {perm(t) for t in range(16)}==set(range(16))
            assert all(t%4==perm(t)%4 for t in range(16))
            assert perm(0)%8==0
            assert all(perm(t)%8==perm(t%8)%8 for t in range(16))
            assert {((j-k)%3) for j in range(3)}==set(range(3))
            f=perm(r)%8
            s=perm(v) if f%2 else 9
            seen.add(tag+str(f)+str(s))
    assert seen==set(check.cases) and len(seen)==12


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    if x%36==0:
        assert a==448
        a+=200
    assert b<=5
    if tag[9]!='9' and x%32==2*int(tag[9]):c+=1
    if z and tag[8]!='9' and x%16==2*int(tag[8]):
        if a==648:assert t%4==1 and tag[1] in 'BC'
        else:a+=40
        assert a<=648
    extra=int(x%12==0)
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,s,omit,True,extra)
    return a,b,c,s,omit,extra


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,extra=entry
    if not z and not extra:return previous.direct(z,caps,(a,b,c,s,omit,False))
    assert not omit and not s
    H,T,P=right.coefficients(z,caps,a,b,c,extra,bool(z))
    from fourOddDV.audit import saving
    credit=saving(caps,a,b,c) if z else Q()
    assert check.cell(z,caps,a-8,b,c,s,omit,True,extra)==(H,T,P,credit)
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
                if n==180:ok=x%12==0
                if n==280:ok=x%4==0
                if n==336:ok=x%12==4
                if n==240:ok=x%6==0
                if n==420:ok=x%12==0
                if n==400:ok=x%2==0 and (tag[8]=='9' or x%16==2*int(tag[8]))
                if n==352:ok=x%8==6 and (tag[9]=='9' or x%16==2*int(tag[9]))
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        omit=(352,) if tag[9]!='9' else ()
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
