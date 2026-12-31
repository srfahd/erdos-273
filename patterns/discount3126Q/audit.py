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
    assert set(check.raw)=={'3BL01310','3BL01311'}
    seen=set()
    for tag in check.raw:
        y,u,e,h=map(int,tag[4:])
        for i,r,v in product(range(0,8,2),range(8),range(-1,32)):
            # i and r are eighths. v is the transformed address modulo 32,
            # or -1 for no class at 352.
            stats['binary']+=1
            if not h:
                word='999'
            elif not r%2:
                word='9'+str(r-4 if r>=5 else r)+'9'
            elif i==0:
                word='099'
            else:
                i0=2 if i==6 else i
                r0=r%4
                s='9'
                if r0==1:
                    s='8' if v%8!=6 else '3'
                word=str(i0)+str(r0)+s
            seen.add(tag+word)
            k,b,c=map(int,word)
            swaps=set()
            if k!=9 and i!=k:swaps.add(i%4)
            if b!=9 and r!=b:swaps.add(r%4)
            if c==3 and v//2%8!=3:swaps.add(3)
            def perm(t):
                w=t^4 if t%4 in swaps else t
                return w^8 if c==3 and w%8==3 and v>=16 else w
            assert perm(0)%8==0 and 0 not in swaps
            assert k==9 or perm(i)%8==k
            assert b==9 or perm(r)%8==b
            assert c==9 or (c==8 and v%8!=6) or (c==3 and v%8==6 and perm(v//2)==3)
    assert seen==set(check.cases) and len(seen)==11
    for flags in product((False,True),repeat=4):
        if flags[0]:continue
        for bit in (False,True):
            def binary(t):
                w=t^4 if flags[t%4] else t
                return w^8 if bit and w%8==3 else w
            assert binary(0)==0 and {binary(t) for t in range(16)}==set(range(16))
            assert all(binary(t)%4==t%4 for t in range(16))
            for p in (1,2,4,8):
                assert all(binary(t)%p==binary(t%p)%p for t in range(16))


def direct_gain(tag,l,u,d,e,f):
    ts=tuple(t for t in range(16) if 2*t%2**l==2*u)
    b=1+int(all(t%2==0 for t in ts))+int(all(t%8==int(tag[3]) for t in ts))
    b+=int(all(t%8==int(tag[8]) for t in ts))
    c=2+int(all(t%4==int(tag[0]) for t in ts))
    def P(i):
        x=Q(1000,7*(1000-e))
        y=Q(1000,11*(1000-f))
        p=i-Q(7*e,1000)
        q=c-Q(11*f,1000)
        value=max(0,p)*x+max(0,q)*y+x*y*max(0,1+min(0,p)+min(0,q))
        assert value==check.pair(i,c,e,f)
        return value
    def discount(t,j):
        a=counts(1,t,j,tag)[0]
        return Q(max(0,a-d),1000-d)
    rows=[sorted(discount(t,j) for t in ts) for j in range(9)]
    assert all(row==rows[1] for row in rows[2:])
    assert all(x>=y for x,y in zip(rows[0],rows[1]))
    physical=sum(sum(rows[j]) for j in (0,3,6))
    sorted_cost=sum(sum(sorted(col)[:3]) for col in zip(*rows))
    return (P(b+1)-P(b))*(physical-sorted_cost)/864


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,ninth,e,h=map(int,tag[4:8])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    b+=int((x-1-3*ninth)%27==0)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    if z and tag[8]!='9' and x%16==2*int(tag[8]):
        b+=int(b<5)
    if x%36==0:
        assert a==448
        a+=200
    assert b<=5
    if tag[-1]=='3' and x%32==6:c+=1
    if z and tag[9]!='9' and x%16==2*int(tag[9]):
        if a==648:assert t%4==1 and tag[1] in 'BC'
        else:a+=40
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
                if n==336:
                    ok=x%12==4 and (tag[8]=='9' or x%16==2*int(tag[8]))
                if n==400:
                    ok=x%2==0 and (tag[9]=='9' or x%16==2*int(tag[9]))
                if n==352:
                    ok=tag[10]=='9' or (tag[10]=='8' and x%8!=6) or (tag[10]=='3' and x%16==6)
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        omit=tuple(n for n,used in ((336,tag[8]!='9'),(352,tag[10]=='3')) if used)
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
