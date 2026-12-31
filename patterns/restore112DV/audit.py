"""Independent counts, physical coefficients and high corner expansions."""
from collections import Counter,defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd,lcm,ceil
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from even112DV import audit as first
from quarterDistinctV import audit as previous
from octQ0 import audit as octets

core=check.core
m=check.m
P=check.P


def verify(stage):
    z,shape=check.shapes[stage]
    current,fees=core.geometry(z,1,0,check.cut)
    assert shape==current
    raw={(x,y) for y,w in enumerate(shape[0]) for x in range(w)}
    assert len(raw)=={'S':1026,'W':1674,'M':2491}[stage]
    # The upper price of a pure modulus is its compressed intersection.
    for d,cost in fees.items():
        w=256//gcd(d,256)
        h=243//gcd(d,243)
        total=sum(x<w and y<h for x,y in raw)
        assert cost==ceil(Q(total*core.S,lcm(d,P)))
    # Enumerate the fine rank blocks of a half, then take the
    # averages and the three maxima within each capped block.
    def rank(x,p,k):
        return max(i for i in range(k+1) if x<p**(k-i))
    col=[rank(x,2,8) for x in range(128)]
    row=[rank(y,3,5) for y in range(243)]
    count=Counter((col[x],row[y]) for x,y in raw)
    area=Counter(product(col,row))
    assert {k:(n,area[k]) for k,n in count.items()}==core.histogram(shape,8,5)
    groups=defaultdict(list)
    for i,j in area:groups[min(i,4),min(j,2)].append((i,j))
    matrix=Counter()
    for (a,b),block in groups.items():
        size=sum(area[k] for k in block)
        for h,t in product(range(1+(a==4)),range(1+(b==2))):
            used,total=Counter(),Counter()
            for i,j in block:
                total[i*h,j*t]+=area[i,j]
                used[i*h,j*t]+=count[i,j]
            v=size*max(Q(used[q],n) for q,n in total.items())
            for x,y in product(range(h+1),range(t+1)):
                matrix[min(a,3)+x,min(b,1)+y]+=(-1)**(x+y+h+t)*v
    F=core.refined_profile(shape)
    for k,block in groups.items():
        assert F[k]*sum(area[j] for j in block)==matrix[k]
    print(stage,'area',len(raw),'pure fees',len(fees),'fine blocks',len(count),'capped blocks',len(groups))


bits=m.six.bits3

@cache
def coefficients(z,caps,a,b,c,p,rectangle):
    d,e,f=caps
    v,x,y=(Q(1000,prime*(1000-cap)) for prime,cap in zip((5,7,11),caps))
    assert 0<max(v,x,y)<1 and a<=648
    U=min(Q(1),Q(1000-a,1000-d))
    assert U>=v and (not z or 2*x<=1)
    def seven(i):return min(Q(1),x*(7-b-i))
    def eleven(i):return min(Q(1),y*(11-c-i))
    V,W=seven(0),eleven(0)
    common=1+z
    assert b+common<=6 and c+z<=10
    changes=[V-seven(common)]+[V-seven(1)]*min(p,6-b-common)
    D=sum(changes)
    F=W-eleven(z)
    lengths=[max(v/5,min(v,Q(a+200+160*j-d,1000-d))) for j in range(len(changes))]
    assert lengths==sorted(lengths) and V-D>=x and W-F>=y
    assert D<=V-seven(common+len(changes)-1)
    k0=kE=kL=cross=Q()
    if rectangle:
        assert z==1
        def penalty(i,j):
            missing7=max(0,Q(7*e,1000)-b-i)
            missing11=max(0,Q(11*f,1000)-c-j)
            return x*y*max(0,1-missing7-missing11)
        k0=penalty(0,0)
        kL=penalty(0,1)-k0
        remaining=(V-D)*(W-F)-k0-kL
        cross=min(D*F,remaining)
        kE=min(penalty(common,0)-k0,remaining-cross)
        assert min(k0,kL,cross,kE)>=0 and kE+cross<=remaining
        assert k0+kL+kE<=penalty(common,1)
    def nested(X,Y,Z):
        # The shorter events are placed inside the longer ones.
        value=(X-v)*Y*Z
        wall=v
        for width,dec in reversed(list(zip(lengths,changes))):
            value+=(wall-width)*Y*(Z-F)
            Y-=dec
            wall=width
        value+=wall*Y*(Z-F)
        loss=k0*X+kE*lengths[0]+kL*v
        if D:loss+=sum(width*dec*cross/D for width,dec in zip(lengths,changes))
        return max(Q(),value-loss)
    def high(i,j,k):
        X,Y,Z=U-v,V-x,W-y
        if not (i or j or k):
            return nested(X,Y,Z)/((1-v)*(1-x)*(1-y))
        if not (j or k):
            return max(Q(),Y*Z-k0)/((1-x)*(1-y))
        A,B,C=(1 if i else X),(1 if j else Y),(1 if k else Z)
        if not (i or j):
            A=A*B-sum(w*h for w,h in zip(lengths,changes))
            B=1
        if not (i or k):
            A=A*C-v*F
            C=1
        return max(Q(),A*B*C)/(1 if i else 1-v)/(1 if j else 1-x)/(1 if k else 1-y)
    return 1-U,tuple(high(*t) for t in bits),nested(U,V,W)



def run():
    old=check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    tags=labels=cells=tests=0
    events=Counter()
    for stage in check.shapes:
        check.restore(old,stage)
        verify(stage)
        for tag,cert in check.weights(stage):
            tags+=1
            code=m.code_for(tag)
            base=first.check.code_for(tag)
            assert base[:-5]+base[-4:]==code
            labels+=first.directions(base)
            for n in set(core.mixed)|set(core.domain(check.cut)[0][1]):
                for r in range(gcd(n,144)):
                    expected=first.check.allowed(n,r,base,None,check.cut)
                    if n==240:expected &= r%2==0
                    if n in (198,330,378,462):expected &= r%6==4
                    if n==336:expected &= r%12==4
                    assert check.allowed(n,r,code,None,check.cut)==expected
            for key,weight in cert:
                if key[0]!='p':continue
                _,z,l,u,d,e,f,order=key
                tests+=1
                if z>=3:continue
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    a,b,c,s,omit,second=first.counts(z,t,j,tag)
                    assert not second
                    assert m.position(z,t,j,0,code[14:])==(a-8,b,c,s,omit,True)
                    assert z==int((3*j+z-1)%gcd(330,27)==0)
                    assert z==int((3*j+z-1)%gcd(462,27)==0)
                    events[z,(d,e,f),(a,b,c,s,omit,second)]+=1
                    cells+=1
    for z,caps,entry in events:
        a,b,c,s,omit,second=entry
        result=check.cell(z,caps,a-8,b,c,s,omit,True)
        if z:
            assert result[:3]==coefficients(z,caps,a,b,c,0,True)
            assert result[3]==0
        else:
            H,W,p,credit=first.direct(z,caps,entry)
            assert result==(H,tuple(W[k] for k in bits),p,credit)
    print('cases',tags,'tests',tests,'projections',labels,'cells',cells,'distinct coefficients',len(events))
    print('PASS')


if __name__=="__main__":
    run()
