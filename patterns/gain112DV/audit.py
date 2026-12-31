"""Verify transports, physical counts, nested increments and address charges."""
from math import gcd
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check
from restore112DV import audit as previous
m=check.m
core=check.core
bits=previous.bits


@cache
def intervals(a,b,c,d,e,f):
    w=min(200,max(40,200+a-d))
    assert 7*(1000-e)>=2000 and a<=648 and d<=800
    B=lambda j:Q(max(0,(b*7+j)*1000-49*e),49*(1000-e))
    C=lambda j:Q(max(0,(c+j)*1000-11*f),11*(1000-f))
    fixed,rates=check.rates(a,b,c,d,e,f)
    edge=1000-max(d,a)
    for flags in product(range(2),repeat=5):
        h,i,j,k,l=flags
        real=Q()
        for right,length in ((40,40),(w,w-40),(200,200-w),(edge,edge-200)):
            z=14*(right<=w)+(h+k)*(right<=200)+7*j*(right<=40)
            y=(1+i)*(right<=200)+l*(right<=40)
            gain=C(0)*B(z)+B(0)*(C(y)-C(0))
            real+=Q(length,1000-d)*gain
        assert real>=fixed+sum(p*q for p,q in zip(flags,rates))
        if sum(flags)<=1:assert real==fixed+sum(p*q for p,q in zip(flags,rates))


def transport():
    tags=set()
    for r,h,u in product(range(0,8,2),range(3),range(9)):
        t=[x^r if x%2==0 else x for x in range(8)]
        tern=[(j-3*(u//3))%9 if j%3==u%3 else j for j in range(9)]
        assert t[r]==0 and t[3]==3 and t[1]==1 and tern[u]<3
        assert all(t[x%d]%d==t[x]%d for x in t for d in (1,2,4))
        assert sorted(t)==list(range(8)) and sorted(tern)==list(range(9))
        assert all(tern[j]%3==j%3 for j in range(9))
        tags.add('3DL9'+str(h)+str(tern[u]))
    assert tags==set(check.cases)
    return 4*3*9


def run():
    check.install()
    expected=[]
    events=Counter()
    addresses=0
    base=m.m.code_for('3DL9')
    print('placements',transport())
    for tag,cert in check.weights():
        code=check.code_for(tag)
        h,u=map(int,tag[-2:])
        for n in set(core.mixed)|set(core.domain(m.cut)[0][1]):
            g=gcd(144,n)
            for x in range(g):
                ok=m.allowed(n,x,base,None,m.cut)
                if n in (432,576,1152):ok=ok and x%6 in (3,5)
                if n==336:ok=ok and x%16==0
                assert check.allowed(n,x,code,None,m.cut)==ok
                addresses+=1
        tests=[(k,v) for k,v in cert if k[0]=='p']
        expected.append((tag,len(tests)))
        fixed=Q()
        costs=Counter()
        for key,w in tests:
            _,z,l,r,d,e,f,order=key
            if z>=3:continue
            for x in range(4*z,864,6):
                if x%2**l!=2*r:continue
                t,j=x//2%16,x%27//3
                a,b,c,s,omit,stage=previous.first.counts(z,t,j,tag[:4])
                assert not stage
                b+=int(x%48==16)+int(x%6==4 and x%27==1+3*u)
                c+=int(x%6==4 and x%9==1+3*h)
                assert check.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True)
                events[z,(d,e,f),(a,b,c,s,omit,stage)]+=1
                if z:
                    p,row=check.rates(a,b,c,d,e,f)
                    fixed+=w*p
                    for n,v in zip(check.labels,row):
                        costs[n,x%gcd(n,144)]+=w*v
        total,fees=check.reductions(tests,code)
        assert total==fixed/864
        for n,row in fees.items():
            for r,p in row.items():
                direct=costs[n,r]
                if n%9==0 and r%6==4:
                    direct=min(costs[n,y] for y in range(4,18,6))
                assert p*864==direct
    for z,caps,entry in events:
        a,b,c,s,omit,stage=entry
        result=check.cell(z,caps,a-8,b,c,s,omit,True)
        if z:
            assert b<=5 and c<=4 and result[3]==0
            assert result[:3]==coefficients(caps,a,b,c)
            intervals(a,b,c,*caps)
        else:
            H,W,p,credit=previous.first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in bits),p,credit)
    print('cases',len(expected),'tests',sum(n for _,n in expected))
    print('addresses',addresses,'cells',sum(events.values()),'unique',len(events))
    print('interval subsets',intervals.cache_info().misses*32)
    for mode in ('fast','signed'):
        rows=[s.split() for s in (check.here/(mode+'.txt')).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(sum(map(int,x))==int(v)>0 for k,n,*x,v in rows)
        print(mode,min((int(v),k) for k,n,*x,v in rows))
    print('PASS')


def coefficients(caps,a,b,c):
    if b<5:return previous.coefficients(1,caps,a,b,c,0,True)
    from thirdX import audit
    return audit.coefficients(1,caps,a,b,c,0,1)


if __name__=='__main__':run()
