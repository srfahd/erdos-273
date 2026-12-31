"""Audit the 122 cases, cells, address charges and simultaneous increments."""
from collections import Counter
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import gcd
from types import SimpleNamespace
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
    for prefix in check.retained():
        q,i=int(prefix[0]),int(prefix[3])
        for r,v in product(range(q,16,4),range(0,8,2)):
            s=q if q!=i%4 else r%8
            def perm(t):
                if t%4==q:return t^(r^s)
                if i==0 and q==0 and v==6 and t%4==2:return t^4
                return t
            assert perm(r)==s and perm(i)%8==i
            assert {perm(t) for t in range(16)}==set(range(16))
            assert all(perm(t)%4==t%4 and perm(t^8)==perm(t)^8 for t in range(16))
            w=perm(v)%8 if q==0 and prefix[4:]!='000' else 9
            seen.add(prefix+str(s)+str(w))
            stats['placements']+=1
    assert seen==set(check.cases)


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=counts280.counts(z,t,j,tag[:4])
    y,e,h=map(int,tag[4:7])
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    c+=int((x-1-3*y)%9==0)+int(x%4==2*h and (x-1-3*e)%9==0)
    c+=int(x%32==2*int(tag[7]))
    if tag[8]!='9':
        r=next(a for a in range(48) if a%6==4 and a%16==2*int(tag[8]))
        b+=int(x%48==r)
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,s,omit,True)
    return a,b,c,s,omit


@cache
def intervals(a,b,c,d,e,f):
    w=min(200,max(40,200+a-d))
    assert 7*(1000-e)>=2000 and a<=648 and d<=800
    B=lambda j:Q(max(0,(b*7+j)*1000-49*e),49*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    rates=check.rates(a,b,c,d,e,f)
    edge=1000-max(d,a)
    base=check.cell(1,(d,e,f),a-8,b,c,0,False,True)[3]
    for flags in product(range(2),repeat=6):
        h,i,j,k,l,r=flags
        real=Q()
        for right,length in ((40,40),(w,w-40),(200,200-w),(edge,edge-200)):
            z=14*(right<=w)+(h+l)*(right<=200)+7*k*(right<=40)
            y=(1+i+j)*(right<=200)+r*(right<=40)
            gain=C(0)*B(z)+B(0)*(C(y)-C(0))
            real+=Q(length,1000-d)*gain
        assert real>=base+sum(p*q for p,q in zip(flags,rates))
        if sum(flags)<=1:assert real==base+sum(p*q for p,q in zip(flags,rates))
    return rates


@cache
def direct(z,caps,entry):
    a,b,c,s,omit=entry
    if not z:return previous.direct(z,caps,(a,b,c,s,omit,False))
    assert not omit and not s
    return right.direct(z,caps,(a-8,b,c,False))


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
    cells=octets.compare(z,l,u,caps,code)
    if z==1:
        lo,hi=check.t.envelope(z,l,u,caps,code)[0]
        assert all(0<=a<=b<=a+6*(b-a)<=1 for a,b in zip(lo,hi))
        if tag[1] in 'DF':assert lo==hi
    return cells


def prices(keys,code,tag):
    raw=Counter()
    for k,w in keys:
        _,z,l,u,d,e,f,order=k
        if z!=1:continue
        for x in range(4,864,6):
            if x%2**l!=2*u:continue
            a,b,c,s,omit=counts(1,x//2%16,x%27//3,tag)
            for n,v in zip(check.labels,intervals(a,b,c,d,e,f)):
                if v:raw[n,x%gcd(n,144)]+=w*v
    for n,row in check.fees(keys,code).items():
        for r,v in row.items():
            direct=raw[n,r]
            if n%9==0 and r%6==4:
                direct=min(raw[n,y] for y in range(4,18,6))
            assert v*864==direct
            stats['fees']+=1


def run():
    placements()
    check.install()
    octets.check=check.t
    octets.geometry=quarter.geometry
    octets.direct=direct
    right.check=SimpleNamespace(cell=lambda z,caps,a,b,c,o:check.cell(z,caps,a,b,c,0,o,True))
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        old=check.m.code_for(tag[:7]+('Q' if tag[:7] in ('0DL2110','0FL2110') else 'A'))
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                ok=check.m.allowed(n,x,old,None,check.cut)
                if n==352:ok=ok and x==2*int(tag[7])
                if n==336 and tag[8]!='9':ok=ok and x%16==2*int(tag[8])
                if n==378:ok=ok and x%6==5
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
    print("subsets",intervals.cache_info().misses*64)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        for k,n,*terms,v in rows:
            assert len(terms)==8 and sum(map(int,terms))==int(v)>0
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
