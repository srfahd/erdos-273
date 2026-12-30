"""Recompute the physical coefficients by subtracting improvements from unmarked widths."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
from moreRightFV import check as base
Q=check.Q

def table():
    result={}
    for line in (base.here/'support.txt').read_text().splitlines()[3:-1]:
        m,d,*allowed=map(int,line.split())
        assert m not in result and m%d==0 and 24%d==0
        result[m]=d,set(allowed)
    assert len(result)==77
    return result


def directions(tag,code):
    sup=table()
    i,q,h=map(int,tag[3:])
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,6),100:(4,2),250:(2,0),112:(16,0),240:(2,0),
            280:(8,2*q),420:(4,0),336:(16,2*i)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210,270,330,378,420,336)})
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,j=binary.get(m,(1,0))
        d,allowed=sup.get(m,(1,{0}))
        expected={t%g for t in range(j,144,k)
                  if t%6 in zones.get(m,range(6)) and t%d in allowed}
        assert actual==expected and actual,(tag,m,actual,expected)
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    i,q,h=map(int,tag[3:])
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(6,0),100:(2,0),126:(0,1),150:(0,0),
          270:(0,1 if tag[2]=="B" else 4),250:(0,0),112:(0,0),336:(2*i,1),
          70:(0,0),210:(0,1),280:(2*q,0),420:(0,1),330:(0,1),462:(0,1)}
    if h!=9:dest[378]=(0,3*h+1)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    assert (330 in active)==(462 in active)==(z==1)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w in (5,25,125))
    b,c=low.count(7),low.count(11)
    assert b<=5 and c+z<=10
    n=min(6-b,low.count(35))
    result=total,b,c,0,False,t%2,(low.count(35)-1-z,tag[:3])
    assert result==check.position(z,t,j,0,code[14:]),(z,t,j,tag,result)
    return total,b,c,n,t%2,tag,result


@cache
def direct(z,caps,entry):
    a,b,c,n,odd,tag,result=entry
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1 and (not z or 2*r<=1)
    M=min(Q(1),Q(1000-a,1000-d))
    U=max(M,v)
    R=lambda i:min(Q(1),r*(7-b-i))
    S=lambda i:min(Q(1),w*(11-c-i))
    V,W=R(0),S(0)
    g=min(n,1+z)
    assert g>0
    F=W-S(z)
    pieces=[V-R(g)]+[V-R(1)]*(n-g)
    D=sum(pieces)
    lengths=[min(v,max(v/5,Q(200+a+160*i-d,1000-d))) for i in range(len(pieces))]
    if d<=208+240*(1-z)+odd*(40+200*(1-z)):
        lengths[0]=min(U,Q(1000-a,1000-d),v*Q(24-5*(1-z+odd),25))
    if a>800:
        assert not z and b==0 and n==1 and M<=lengths[0]
        lengths[0]=v
    assert lengths==sorted(lengths) and lengths[-1]<=v
    J=sum(x*y for x,y in zip(pieces,lengths))
    k0=kE=kL=Q(0)
    cross=Q(0)
    if z:
        def corner(i,j):
            # Penalty at each axis is the unused portion below its cap.
            x=min(Q(0),b+i-Q(7*e,1000))
            y=min(Q(0),c+j-Q(11*f,1000))
            return r*w*max(0,1+x+y)
        k0=corner(0,0)
        kL=corner(0,1)-k0
        budget=(V-D)*(W-F)
        cross=min(D*F,budget-k0-kL)
        kE=min(corner(g,0)-k0,budget-cross-k0-kL)
        assert 0<=min(kE,kL,k0,cross) and k0+kE+kL+cross<=budget
    assert V-D>=r and W-F>=w and 0<=D*lengths[0]<=J<=v*D
    def adjusted(X,Y,Z):
        old=X*Y*Z-J*(Z-F)-Y*F*v
        extra=k0*X+kL*v+kE*lengths[0]+(J*cross/D if D else 0)
        return max(Q(0),old-extra)
    pure=adjusted(U,V,W)*M/U
    widths={}
    for i,j,k in octets.bits:
        X,Y,Z=U-v,V-r,W-w
        raw=Q(1)
        if i and not j and not k:raw=max(Q(),Y*Z-k0)
        elif not (i or j or k):raw=adjusted(X,Y,Z)
        elif not i and not j:raw=max(Q(),X*Y-J)
        elif not i and not k:raw=max(Q(),X*Z-v*F)
        elif not i:raw=X
        elif not j:raw=Y
        elif not k:raw=Z
        widths[i,j,k]=raw/(1 if i else 1-v)/(1 if j else 1-r)/(1 if k else 1-w)
    expect=1-U,tuple(widths[bits] for bits in octets.bits),pure,Q()
    got=check.cell(z,caps,*result)
    assert got==expect,(z,caps,entry,got,expect)
    return 1-U,widths,pure,Q()


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    cases=Counter()
    # Digits 10,30,40,60,F correspond to 0,1,2,3,4.
    # Inside F choose lifts 4 for 150 and 9 for 100.
    clipped=0
    for e,i,q,h,j in product(range(0,8,2),range(0,8,2),range(0,4,2),range(3),range(9)):
        # Normalize 112 at e to zero. Within quarter two we can then
        # interchange eighths two and six without disturbing quarter zero.
        def image(t):
            r=t^e if not t%2 else t
            return r^4 if (i^e)==6 and r%4==2 else r
        assert image(e)==0 and image(i) in (0,2,4)
        assert image(1)==1 and image(3)==3
        assert set(map(image,range(8)))==set(range(8))
        for t in range(8):
            assert image(t)%2==t%2 and image(t^4)==image(t)^4
        # After the normalization of 112 the support table is invariant
        # under the remaining swap, since every recorded divisor divides 24.
        a,b=image(i),image(q)%4
        # Move the third h of 126 to zero, then the third of 270 to 0 or 1.
        t0=j%3
        second=(h+1)%3 if h==t0 else t0
        order=[h,second,3-h-second]
        def perm(u):
            return order.index(u%3)+3*((u//3-j//3)%3)
        assert set(map(perm,range(9)))==set(range(9))
        assert perm(h)%3==0 and perm(j)==int(h!=t0)
        tag='3N'+"BC"[perm(j)]+str(a)+str(b)+"9"
        cases[tag]+=1
    assert set(cases)==set(check.tags)
    print("placements",sorted(cases.items()))
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        assert code[0]!=code[1]
        locations+=directions(tag,code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            cap,(zone,r,job)=check.request(key,code,check.cut)
            if not z and l>=3 and u%4==1:
                assert cap==112 and d<800
                clipped+=1
                _,high,pure=check.factors(z,l,u,(d,e,f),code)
                v7,v11=Q(1000,7*(1000-e)),Q(1000,11*(1000-f))
                for (bits,k,outer),value in high.items():
                    i,j,h=bits
                    y=1 if j else (min(1,6*v7)-v7)/(1-v7)
                    w=1 if h else (min(1,10*v11)-v11)/(1-v11)
                    # On q1 there is one column from 70 after enlargement,
                    # one singleton at 11 from 22, and no variation in j.
                    assert k>=l or value==0
                    if k>=l:
                        assert value==y*w*(1 if i else -Q(88,800-d)),(k,l,bits,value)
            else:assert cap==0
            assert z==zone and l>=2
            support[z,r]+=1
            for t in range(u,8,2**(l-1)):
                cells=[counts(z,t,j,tag) for j in range(9)]
                assert all(row[4]==t%2 for row in cells)
                odd=t%2
                low=200+8*(tag[1]!="3" and not(not z and odd and tag[1]=="S"))+240*(not z)+odd*(40+200*(not z))
                assert min(row[0] for row in cells)>=low
                short=(5*(t%2+1-z)+int(tag[1]=="N") if d<=low else 0)
                assert r==short
                for k5 in {x[2] for x in check.core.mixed.values()}-{0}:
                    for side in (min,max):
                        a=Q(1,5**k5)
                        assert 20*side(a,Q(25-r,125))==(20-r)*side(a,Q(1,5))+r*side(a,Q(1,25))
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("clipped tests",clipped)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,r in rows]
        print(mode,min((int(r),t) for t,n,r in rows))
        assert all(int(r)>0 for t,n,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
