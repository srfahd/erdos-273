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
from moreLeftFV import check as base
Q=check.Q

def table():
    result={}
    for line in (base.here/'support.txt').read_text().splitlines()[3:-1]:
        m,d,*allowed=map(int,line.split())
        assert m not in result and m%d==0 and 24%d==0
        result[m]=d,set(allowed)
    assert len(result)==82
    return result


def directions(tag,code):
    sup=table()
    e,i,q=map(int,tag)
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,6),100:(4,2),250:(2,0),112:(16,0),240:(16,2*e),352:(32,6),
            280:(8,2*q),420:(4,0),336:(16,2*i)}
    zones={m:{0} for m in (30,60,150,240,270)}
    zones.update({m:{4} for m in (42,66,126,210,330,378,420,336)})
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
    e,i,q=map(int,tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(6,0),100:(2,0),126:(0,1),150:(0,0),
          240:(2*e,0),352:(6,0),270:(0,0),250:(0,0),112:(0,0),336:(2*i,1),
          70:(0,0),210:(0,1),280:(2*q,0),420:(0,1),330:(0,1),462:(0,1)}
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    assert (330 in active)==(462 in active)==(z==1)
    duplicate=270 in active and 40 in active
    if duplicate:active.remove(270)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w in (5,25,125))
    b,c=low.count(7),low.count(11)
    assert b<=5 and c+z<=10
    n=min(6-b,low.count(35))
    result=total,b,c,200*duplicate,False,t%2,(low.count(35)-1-z,"3N0")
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
        assert not z and ((a==888 and b==0 and n==1) or
                          (a==848 and b in (1,2) and n in (1,2)))
        assert all(M<=w for w in lengths)
        lengths=[v]*n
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
    pure=adjusted(U,V,W)*M/U if a!=848 else M*R(n)*W
    credit=Q(max(0,a+result[3]-d)-max(0,a-d),1000-d)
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
    expect=1-U,tuple(widths[bits] for bits in octets.bits),pure,credit
    got=check.cell(z,caps,*result)
    assert got==expect,(z,caps,entry,got,expect)
    return 1-U,widths,pure,credit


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
    clipped=0
    # Eighth 0 is already fixed by 112. The support table is imposed
    # after this normalization and uses only divisors of 24.
    for e,i,q,l,h,j in product((2,4,6),range(0,8,2),(0,2),range(3,16,4),range(3),range(9)):
        def image(t):
            if t%4==3:return t^(l^3)
            if t%4==2 and (e==6 or e==4 and i==6):return t^4
            return t
        assert image(0)==0 and image(l)==3
        assert image(e) in (2,4) and (image(e),image(i))!=(4,6)
        assert image(q)%4==q
        assert set(map(image,range(16)))==set(range(16))
        for t in range(16):
            assert image(t)%4==t%4
            assert image(t)%8==image(t%8)%8
        # The third of 126 is in region 1, the ninth of 270 in region 0.
        def ternary(z,t):
            return (t-(j if z==0 else h))%9
        for z in range(2):
            assert {ternary(z,t) for t in range(9)}==set(range(9))
            assert all(ternary(z,t)%3==ternary(z,t%3)%3 for t in range(9))
        assert ternary(0,j)==0 and ternary(1,h)%3==0
        tag=str(image(e))+str(image(i))+str(q)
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
                low=208+240*(not z)+odd*(40+200*(not z))
                assert min(row[0] for row in cells)>=low
                short=(5*(t%2+1-z)+1 if d<=low else 0)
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
        assert expected==[(t,int(n)) for t,n,v,c,r in rows]
        print(mode,min((int(r),t) for t,n,v,c,r in rows))
        assert all(int(v)+int(c)==int(r)>0 for t,n,v,c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
