"""Direct projections, physical cells and intersection saving."""
from collections import Counter
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from restore112DV import audit as previous
from even112DV import audit as first
from quarterDistinctV import audit as geometry
from octQ0 import audit as octets
Q=check.Q

def saving(caps,a,b,c):
    d,e,f=caps
    U=min(Q(1),Q(1000-a,1000-d))
    V=Q(200,1000-d)
    J=max(V/5,min(V,Q(200+a-d,1000-d)))
    assert 0<J<=V<=U
    def loss(i,j):
        return Q(max(0,1000*i-7*e),7*(1000-e))*Q(max(0,1000*j-11*f),11*(1000-f))
    joint=J*loss(b+2,c+1)+(V-J)*loss(b,c+1)+(U-V)*loss(b,c)
    cross=J*(loss(b+2,c+1)-loss(b+2,c)-loss(b,c+1)+loss(b,c))
    assert 0<=cross<=joint
    return joint-cross

def run():
    check.install()
    octets.geometry=geometry.geometry
    octets.check=check.t
    labels=set(check.core.mixed)|set(check.core.domain(check.cut)[0][1])
    assert len(labels)==544
    projections=cells=tests=0
    events=Counter()
    for tag,cert in check.weights():
        h,y=map(int,tag[4:])
        code=check.code_for(tag)
        for n in labels:
            g=gcd(n,144)
            for x in range(g):
                yes=check.prev.allowed(n,x,code,None,check.cut)
                if n==336:yes &= x%16==0
                if n==396:yes &= x%6==4 and x%4==2*h
                assert check.allowed(n,x,code,None,check.cut)==yes
                projections+=1
        for key,w in cert:
            if key[0]!='p':continue
            _,z,l,u,d,e,f,order=key
            tests+=1
            if z>=3:continue
            for t,j in product(range(u,16,2**(l-1)),range(9)):
                a,b,c,s,omit,second=first.counts(z,t,j,tag[:4])
                assert not second
                def meets(n,x0,y0):
                    return (2*t-x0)%gcd(32,n)==0 and (3*j+z-y0)%gcd(27,n)==0
                b+=meets(336,0,1)
                c+=meets(198,0,1+3*y)
                assert z==meets(330,0,1)==meets(462,0,1)
                assert check.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True)
                events[z,(d,e,f),(a,b,c,s,omit,False)]+=1
                cells+=1
    for z,caps,entry in events:
        a,b,c,s,omit,second=entry
        result=check.cell(z,caps,a-8,b,c,s,omit,True)
        if z:
            assert result[:3]==previous.coefficients(z,caps,a,b,c,0,True)
            assert result[3]==saving(caps,a,b,c)
        else:
            H,W,p,credit=first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in previous.bits),p,credit)
    print("cases",len(check.tags),"tests",tests,"projections",projections,"cells",cells,"coefficient checks",len(events))
    print("PASS")

if __name__=="__main__":
    run()
