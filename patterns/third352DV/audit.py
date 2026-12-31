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
    assert set(check.raw)=={'3'+d+'L0'+y+'0'+y+h for d in 'CDF'
                           for y in ('12' if d=='C' else '1') for h in '01'}
    seen=set()
    for tag in check.raw:
        for i,j,w,x in product(range(0,8,2),range(8),range(3),(-1,0,1,2,3,4,5,7)):
            r=f=s=9
            if int(tag[7]):
                if not j%2:
                    f=2 if j==6 else j
                elif i==0:
                    r=0
                else:
                    r=2 if i==6 else i
                    f=j%4
                if (r,f)==(4,1) or tag[1] in 'DF' and (r,f) in ((9,2),(2,1)):
                    s=x%2
            swaps=set()
            if r!=9 and i!=r:swaps.add(i%4)
            if f!=9 and j!=f:swaps.add(j%4)
            def perm(t):
                return t^4 if t%4 in swaps else t
            assert perm(0)==0 and {perm(t) for t in range(8)}==set(range(8))
            assert all(t%4==perm(t)%4 for t in range(8))
            assert r==9 or perm(i)==r
            assert f==9 or perm(j)==f
            assert s==9 or s==x%2
            v=int(tag[1] in 'DF' and w!=0)
            def ternary(a):
                return (2*a)%3 if v and w==2 else (a+v-w)%3
            assert {ternary(a) for a in range(3)}==set(range(3))
            assert ternary(w)==v and (tag[1]=='C' or ternary(0)==0)
            seen.add(tag+str(r)+str(f)+str(v)+str(s))
            stats['placements']+=1
    assert seen==set(check.cases) and len(seen)==68


def direct_gain(tag,l,u,d,e,f):
    ts=tuple(t for t in range(16) if 2*t%2**l==2*u)
    b=1+int(all(t%2==0 for t in ts))+int(all(t%8==0 for t in ts))
    b+=int(all(t%8==int(tag[8]) for t in ts))
    c=2+int(all(t%4==3 for t in ts))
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
    return (P(c+1)-P(c))*(physical-sorted_cost)/864


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    if tag[8]!="9" and x%6==4 and x%16==2*int(tag[8]):b+=int(b<5)
    if z and tag[9] not in ("9","N") and x%16==2*int(tag[9]):
        if a==648:assert t%4==1 and tag[1] in 'BC'
        else:a+=40
        assert a<=648
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    if x%12==0 and x%9==3*int(tag[10]):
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
        assert all(0<=a<=b<=1 for a,b in zip(lo,hi))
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
    bonuses={}
    for tag,cert in check.weights():
        code=check.code_for(tag)
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                ok=check.m.m.allowed(n,x,code,None,check.cut)
                if n in (198,378):ok=x%6==4
                if n==396:ok=x%6==4 and x%4==2*int(tag[7])
                if n==462:ok=x%6==4
                if n==336:ok=x%6==4 and x%4==0 and (tag[8]=="9" or x%16==2*int(tag[8]))
                if n==352:ok=x%8!=6 and (tag[11]=='9' or x%2==int(tag[11]))
                if n==180:ok=x%12==0
                if n==240:ok=x%6==0
                if n==400:ok=x%2==0 and (tag[9]=='9' or x%16==2*int(tag[9]))
                if n==280:ok=x%4==0
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        expected.append((tag,len(keys)))
        stats['charges']+=intervals.audit(keys,code,check.allowed,check.position,(336,) if tag[8]!="9" else ())
        total=Q()
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            stats['cells']+=compare(z,l,u,(d,e,f),tag)
            if z==1:
                g=direct_gain(tag,l,u,d,e,f)
                assert g==check.overlap(tag,z,l,u,d,e,f)
                total+=g*w
                stats['overlaps']+=1
        bonuses[tag]=total*10**15//sum(w for _,w in keys)
    print("increments",intervals.direct.cache_info().misses*len(check.types))
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        for k,n,b,c,t,g,v in rows:
            assert int(t)>=0 and int(g)==bonuses[k]>=0 and int(b)+int(c)+int(t)+int(g)==int(v)>0
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
