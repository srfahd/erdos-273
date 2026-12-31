"""Independent integration of the individual increments and CRT check."""
from collections import Counter,defaultdict
from functools import cache
from fractions import Fraction as Q
from math import gcd,lcm
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check


def verify_types():
    found=[]
    for n in check.core.mixed:
        if n in (22,28,42,66,70,88,112,126,198,210,330,378,396):continue
        if bool(n%7)==bool(n%11):continue
        found.append(n)
        m=n
        for p in (2,3,5,7,11):
            while m%p==0:m//=p
        assert m==1
    assert tuple(sorted(found))==check.labels


@cache
def direct(a,b,c,d,e,f):
    edge=min(1000-d,1000-a)
    width=min(200,max(40,200+a-d))
    assert edge>=200 and 0<=b<=5 and 0<=c<=6
    def loss(i,j):
        L=lambda count,p,x:Q(max(0,p*count*1000-x*p),p*(1000-x))
        B=lambda t:L(Q(b+t,7),7,e)
        C=lambda t:L(Q(c+t,11),11,f)
        return B(i)*C(0)+C(j)*B(0)-C(0)*B(0)
    # Integrate in units of 1/(1000-d).
    def integral(h,i,j):
        w=edge if h==0 else width if (h,i)==(1,1) else Q(1000,5**h)
        assert 0<w<=edge
        points=sorted({0,width,200,edge,w})
        change=Q()
        for u,v in zip(points,points[1:]):
            if v>w:continue
            k=2*int(v<=width)
            r=int(v<=200)
            x=Q(7,7**i) if i else 0
            y=Q(11,11**j) if j else 0
            change+=(v-u)*(loss(k+x,r+y)-loss(k,r))
        return change/(1000-d)
    row=dict(check.rates(a,b,c,d,e,f))
    for typ in check.types:
        value=integral(*typ)
        assert value>=0 and value*check.scale//1==row.get(typ,0),(a,b,c,d,e,f,typ,value,row.get(typ,0))
    return row


@cache
def rotations(n):
    h=n
    while h%2==0:h//=2
    while h%3==0:h//=3
    r=n//h
    g=gcd(144,n)
    k=gcd(864,r)
    period=lcm(864,r)
    assert period*gcd(864,r)==864*r and k%g==0
    # For every compatible lift, enumerate one CRT cell for every
    # possible physical residue. All have measure 1/period.
    return period,tuple(tuple(tuple(x for x in range(4,864,6) if (x-i)%k==0)
                              for i in range(y,k,g)) for y in range(g))


def audit(keys,code,allowed,position,omit=()):
    rows=defaultdict(Counter)
    for (_,z,l,u,d,e,f,order),weight in keys:
        if z!=1:continue
        for t in range(u,16,2**(l-1)):
            for j in range(9):
                x=next(v for v in range(2*t,864,32) if v%27==1+3*j)
                a,b,c,*_=position(1,t,j,0,code[14:])
                for typ,v in direct(a+8,b,c,d,e,f).items():
                    rows[typ][x]+=weight*v
    costs=check.fees(keys,code,allowed,position,omit)
    assert set(costs)==set(check.labels)-set(omit)
    for n,vals in costs.items():
        p,cells=rotations(n)
        row=rows[check.core.mixed[n][2:]]
        assert set(vals)=={y for y in range(gcd(n,144)) if allowed(n,y,code,None,check.cut)}
        for y,gain in vals.items():
            assert gain*(p*check.scale)==min(sum(row[x] for x in part) for part in cells[y])
    return sum(map(len,costs.values()))
