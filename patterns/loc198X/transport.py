"""Direct reconstruction of the normalized 280 and 336 projections in loc198X."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
if __package__:
    from . import check as m
else:
    import check as m
from octQ0 import audit as octets
from markSmall60V import audit as basic
from batch420DV.audit import coefficients
if not __debug__:raise RuntimeError("Enable assertions")
stats=Counter()

def split():
    qh={(q,i) for q,i in product(range(4),range(0,8,2))}
    joins={(x,y) for x in range(0,8,4) for y in range(48) if y%12 in (0,4,5,10,11)}
    hit=Counter()
    for q,h in qh:
        shift=q if not q%2 else h%4
        def image(t):
            r=t^shift if not t%2 else t
            if (h^shift)>=4 and r%4==(h^shift)%4:r^=4
            return r
        q2,h2=image(q)%4,image(h)
        tags=[k for k in m.cases if k[0]==str(q2) and k[3]==str(h2)]
        for x,y in joins:
            x2=2*(image(x//2)%4)
            y2=next(w for w in range(48) if w%3==y%3 and w%16==(2*image(y//2)+y%2)%16) if not y%2 else y
            winners=set()
            for k in tags:
                code=m.code_for(k)
                ok=lambda n,r:m.allowed(n,r,code,None,m.cut)
                if ok(280,x2) and ok(336,y2):
                    if k[4]!='9':assert 2*int(k[4])==x2
                    if k[5] not in '89':assert y2%16==2*int(k[5]) and y2%12==4
                    if k[5]=='8':assert y2%12!=4
                    winners.add(k)
            assert winners
            hit.update(winners)
            stats["choices"]+=1
    assert set(hit)==set(m.cases)
    return hit

@cache
def entry(tag,z,t,j):
    q,h,a,i=map(int,(tag[0],tag[3],tag[4],tag[5]))
    x=next(n for n in range(2*t,864,32) if n%27==z+3*j)
    def hits(m,r):return not (x-r)%gcd(m,864)
    A=8+200*(1+hits(30,0)+hits(40,2)+hits(60,6))+40*(hits(100,2)+hits(150,0))
    C=1+hits(66,4)+hits(88,2*q)
    I=0 if i>7 else hits(336,next(n for n in range(2*i,48,16) if n%3==1))
    B=int(hits(28,0))+hits(42,4)+hits(112,2*h)+hits(126,10)+I
    if B==5:
        assert tag=="0XL292" and z and j%3==0
        stats["truncated physical cells"]+=1
    assert B<=5
    P=int(a<4 and hits(280,2*a))
    row=A-8,min(B,4),C,hits(60,6),P
    assert row==m.position(z,t,j,0,m.code_for(tag)[14:])
    return row

@cache
def direct(z,caps,row):
    a,b,c,omit,p=row
    A=a+8
    if omit:
        assert not z and not p
        d,e,f=caps
        H=Q(max(0,min(A,800)-d),1000-d)
        U=min(Q(1),Q(1000-A,1000-d))
        V=min(Q(1),Q(1000*(7-b),7*(1000-e)))
        W=min(Q(1),Q(1000*(11-c),11*(1000-f)))
        def value(bit,prime,cap,mass):
            r=Q(1000,prime*(1000-cap))
            return Q(1) if bit else (mass-r)/(1-r)
        pure=U*V*W
        widths=tuple(value(i,5,d,1-H)*value(j,7,e,V)*value(k,11,f,W) for i,j,k in octets.bits)
    else:
        H,widths,pure=coefficients(z,caps,A,b,c,p,bool(z))
    assert m.cell(z,caps,*row)==(H,widths,pure,0)
    return H,dict(zip(octets.bits,widths)),pure,Q()

def run():
    m.install()
    octets.geometry=basic.previous.geometry
    octets.check=m.t
    octets.direct=direct
    print(sorted(split().items()))
    for tag,cert in m.weights():
        code=m.code_for(tag)
        octets.counts=lambda z,t,j,slot:entry(tag,z,t,j)
        for z,t,j in product(range(2),range(16),range(9)):
            entry(tag,z,t,j)
        for k,w in cert:
            if k[0]!='p':continue
            _,z,l,h,d,e,f,order=k
            stats["coefficients"]+=octets.compare(z,l,h,(d,e,f),code)
            stats["tests"]+=1
    for k,v in sorted(stats.items()):print(k,v)
    print("PASS")
if __name__=="__main__":run()
