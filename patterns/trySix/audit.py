"""Count the compulsory lengths by divisibility and expand the complementary terms."""
if not __debug__:
    raise RuntimeError("Enable assertions")

if __package__:
    from . import marks as m
else:
    import marks as m
from math import gcd
from fractions import Fraction as Q
import gzip,json
from functools import cache
from collections import Counter


@cache
def direct(z,t,j,bits):
    h=int(bits[1])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),60:(2*h,0),66:(0,1),70:(0,0),100:(2,0),126:(0,1),280:(0,0),420:(0,1)}
    if t%4!=3:points|={150:(0,0),210:(0,1)}
    live={a for a,(x,y) in points.items() if not (2*t-x)%gcd(a,32) and not (z+3*j-y)%gcd(a,27)}
    low=[gcd(a,385**3) for a in live]
    a=sum(1000//x for x in low if x in (5,25))
    b,c,n=(low.count(x) for x in (7,11,35))
    assert n+b<=7
    if n+b==7:assert z==1 and t%4==0 and j%3==0 and n==4
    return a,b,(c,min(n,6-b))


@cache
def widths(z,caps,a,b,pair):
    d,e,f=(Q(x,1000) for x in caps)
    c,n=pair
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(d,e,f)))
    U=1-min(1-v,max(0,(Q(a,1000)-d)/(1-d)))
    D=[min(1-r,max(Q(),(Q(b+i,7)-e)/(1-e))) for i in range(n+1)]
    gap=D[1]-D[0]
    assert all(D[i+1]-D[i]>=gap for i in range(n))
    W=1-min(1-s,max(Q(),(Q(c,11)-f)/(1-f)))
    spare=max(0,d-Q(a,1000))/(1-d)
    masses=[]
    for i in range(n):
        change=min(spare,v*Q(4,5))
        masses.append(v-change)
        spare-=change
    H,F,P,C=m.cell(z,caps,a,b,pair)
    assert H==1-U and C==0
    Y=1-D[0]
    assert P==W*((Y-n*gap)*U+sum(gap*(U-w) for w in masses))
    for (i,j,k),result in zip(m.prev.b.prev.prev.bits3,F):
        if i==j==0 and max(v,r,s)<1:
            raw=(Y-r-n*gap)*(U-v)+sum(gap*(U-w-v) for w in masses)
            val=max(0,raw)/((1-v)*(1-r))
        else:
            val=1 if i or v==1 else (U-v)/(1-v)
            if not j and r<1:val*=(Y-r)/(1-r)
        if not k and s<1:val*=(W-s)/(1-s)
        assert val==result


count=Counter()
for tag in m.check.tags:
    code=m.prev.code_for(tag)
    for key,w in json.load(gzip.open(m.check.here/(tag+".gz"))):
        if key[0]!='p' or key[1]>=2:continue
        _,z,l,u,d,e,f,_=key
        for t in range(u,16,2**(l-1)):
            for j in range(9):
                values=direct(z,t,j,tag[:3])
                assert values==m.position(z,t,j,0,code[7:])
                count[values[2][1]]+=1
                widths(z,(d,e,f),*values)
assert set(count)=={1,2,3,4}
print("marks and counts",sorted(count.items()))
print("positions",direct.cache_info().currsize,"with multiplicity",sum(count.values()))
print("physical profiles",widths.cache_info().currsize)
print("PASS")
