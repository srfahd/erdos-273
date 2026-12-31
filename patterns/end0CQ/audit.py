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
    assert set(check.raw)=={'0CL'+i+y+'0'+y+h for i,y,h in product('02','12','01')}
    seen=set()
    for tag in check.raw:
        i=int(tag[3])
        for r,v,k in product(range(8),range(0,16,4),range(3)):
            # r is the eighth of 400, v the sixteenth of 352, k the third of 180.
            stats['placements']+=1
            f=r if r<4 or r%4==i else r-4
            if tag[3]==tag[7]=='0':f=9
            s=0 if i==2 and tag[7]=='1' and f in (1,3) else 9
            flags=set()
            if f!=9 and r!=f:flags.add(r%4)
            if s==0 and v%8:flags.add(0)
            def perm(t):
                w=t^4 if t%4 in flags else t
                return w^8 if s==0 and w%8==0 and v>=8 else w
            assert {perm(t) for t in range(16)}==set(range(16))
            assert all(t%4==perm(t)%4 for t in range(16))
            assert perm(i)%8==i and (f==9 or perm(r)%8==f) and (s==9 or perm(v)==s)
            assert all(perm(t)%8==perm(t%8)%8 for t in range(16))
            assert {((j-k)%3) for j in range(3)}==set(range(3))
            seen.add(tag+str(f)+str(s))
    assert seen==set(check.cases) and len(seen)==32


def direct_gain(tag,l,u,d,e,f):
    ts=tuple(t for t in range(16) if 2*t%2**l==2*u)
    b=1+int(all(t%2==0 for t in ts))+int(all(t%8==int(tag[3]) for t in ts))
    c=2+int(all(t%4==int(tag[0]) for t in ts))
    def P(i):
        x=Q(1000,7*(1000-e))
        y=Q(1000,11*(1000-f))
        p=b-Q(7*e,1000)
        q=i-Q(11*f,1000)
        value=max(0,p)*x+max(0,q)*y+x*y*max(0,1+min(0,p)+min(0,q))
        assert value==check.pair(b,i,e,f)
        return value
    def discount(t,j):
        a=counts(1,t,j,tag)[0]
        return Q(max(0,a-d),1000-d)
    rows=[sorted(discount(t,j) for t in ts) for j in range(9)]
    assert all(row==rows[0] for j,row in enumerate(rows) if j!=1)
    assert all(x>=y for x,y in zip(rows[1],rows[0]))
    physical=sum(sum(rows[j]) for j in range(int(tag[4]),9,3))
    sorted_cost=sum(sum(sorted(col)[:3]) for col in zip(*rows))
    inc=P(c+1)-P(c)
    if all(t%2==int(tag[7]) for t in ts):inc+=P(c+2)-P(c+1)
    return inc*(physical-sorted_cost)/864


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
    if tag[-1]=='0' and x%32==0:c+=1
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
    bonuses={}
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
                if n==352:ok=x%8==0 and (tag[9]=='9' or x%16==0)
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        omit=(352,) if tag[9]=='0' else ()
        assert omit==check.omitted(tag)
        stats['fees']+=intervals.audit(keys,code,check.allowed,check.position,omit)
        expected.append((tag,len(keys)))
        total=Q()
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
            if z==1:
                g=direct_gain(tag,l,u,d,e,f)
                assert g==check.gain(tag,l,u,d,e,f)
                total+=g*w
                stats['overlaps']+=1
        bonuses[tag]=total*10**15//sum(w for _,w in keys)
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    stats['rates']=intervals.direct.cache_info().misses*len(intervals.check.types)
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(len(terms)==4 and int(terms[-1])==bonuses[k] and sum(map(int,terms))==int(v)>0 for k,n,*terms,v in rows)
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
