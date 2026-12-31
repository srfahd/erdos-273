"""Reconstruct the digit alternatives, the local shortening and the physical cells."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from cross3C import audit as previous
octets,quarter=previous.octets,previous.quarter
stats=Counter()


def placements(cases):
    expected=set()
    for w,i in ((0,2),(0,4),(1,4)):
        for p,k in product((0,2),(10,30,40,60,150)):
            d={10:'D',30:'D',40:'D',60:'S',150:'F'}[k]
            expected.add(f'3CL02021{p}{i}317K{w}{d}')
            stats['placements']+=1
    assert set(cases)==expected and len(cases)==18


@cache
def physical(z,t,j,tag,selected=(0,3,6)):
    a,b,c,s,omit,extra=previous.physical(z,t,j,tag[:-1],selected)
    x=next(v for v in range(2*t,864,32) if v%27==3*j+z)
    on=x%8==2*int(tag[8])
    if on and (not z or tag[-1]=='S'):extra-=1
    amount=0
    if not z and on:
        if tag[-1]=='D' and j in selected:amount=200
        if tag[-1]=='F':amount=40
    return a,b,c,s,omit,extra,amount


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit,extra,amount=physical(z,t,j,tag)
    assert check.position(z,t,j,0,check.code_for(tag)[14:])==(a-8,b,c,s,omit,True,extra,amount)
    return a,b,c,s,omit,extra,amount


@cache
def direct(z,caps,entry):
    a,b,c,s,omit,extra,amount=entry
    H,T,P,credit=previous.direct(z,caps,entry[:-1])
    d,e,f=caps
    if amount and d<=a:
        assert not z and a in (448,648) and not omit
        if amount==200:assert a==648
        else:assert amount==40
        rate=Q(1000,7*(1000-e))
        old=min(Q(1),rate*(7-b-1-extra))
        new=min(Q(1),rate*(7-b-2-extra))
        assert old>=new>=rate
        credit+=(old-new)*Q(amount,1000-d)
    assert check.cell(z,caps,a-8,b,c,s,omit,True,extra,amount)==(H,tuple(T[k] for k in octets.bits),P,credit)
    return H,T,P,credit


@cache
def compare(z,l,u,caps,tag):
    code=check.code_for(tag)
    octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
    cells=octets.compare(z,l,u,caps,code)
    if z==1:
        lo,hi=check.t.envelope(z,l,u,caps,code)[0]
        assert all(0<=a<=b<=a+6*(b-a)<=1 for a,b in zip(lo,hi))
    return cells


def run(module=check):
    assert set(module.cases)=={tag for tag,_ in module.weights()}
    placements(module.cases)
    check.install()
    octets.check=check.t
    octets.geometry=quarter.geometry
    octets.direct=direct
    expected=[]
    for tag,cert in module.weights():
        code=check.code_for(tag)
        for k in range(3):
            selected=tuple(range(k,9,3))
            assert len(selected)==3
            def rows(kept):
                return Counter(tuple(physical(0,t,j,tag,kept) for t in range(16)) for j in range(9))
            assert rows(selected)==rows((0,3,6))
            stats['thirds']+=1
        p,i,r,f,e=map(int,tag[8:13])
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                ok=check.m.allowed(n,x,code,None,check.cut)
                if n in (198,378,462):ok=x%6==4
                if n==396:ok=x%6==4 and x%4==2*int(tag[7])
                if n==180:ok=x%12==0
                if n==240:ok=x%6==0 and (e==9 or x%16==2*e)
                if n==280:ok=x%4==0 and (p==9 or x%8==2*p)
                if n==336:ok=x%12==4 and (i==9 or x%16==2*i)
                if n==352:ok=x%8==6 and (r==9 or x%16==2*r)
                if n==400:ok=x%2==0 and (f==9 or x%16==2*f)
                if n==420:ok=x%12=={'0':0,'1':4,'2':10}[tag[-2]]
                assert ok==check.allowed(n,x,code,None,check.cut)
                stats['addresses']+=1
        keys=[(k,w) for k,w in cert if k[0]=='p']
        from all296DV import intervals
        omit=tuple(n for n,v in zip((336,352),(i,r)) if v!=9)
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
        rows=[s.split() for s in (module.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(len(terms)==3 and sum(map(int,terms))==int(v)>0 for k,n,*terms,v in rows)
        print(mode,min((int(v),k) for k,n,*_,v in rows))
    print("PASS")


if __name__=="__main__":run()
