"""Independent coefficients, projections, direction increments and ternary orbits."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-2]
    q=tag[0]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210,270)})
    binary[250]=(2,0)
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))}
        assert actual==expected,(tag,m)
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(0,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0)}
    dest[250]=(0,0)
    dest[270]=(0,1+3*(tag[1]=='C'))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),len(active & {100,150})
    assert result==check.position(z,t,j,0,code[14:])
    return result
@cache
def direct(z,caps,entry):
    a,b,c,lost=entry
    d,e,f=caps
    assert a<800
    v,r,w=(Q(1000,h*(1000-cap)) for h,cap in zip((5,7,11),caps))
    U=min(Q(1),Q(1000-a,1000-d))
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(6-b-z))
    first=max(v/5,Q(5-lost,5)*v-v*max(0,d-a)/200)
    assert 0<first<=v<=U and v<1 and r<=Q(1,2) and w<1
    widths={}
    for i,j,k in octets.bits:
        if i:area=1 if j else (V-r)/(1-r)
        elif j:area=(U-v)/(1-v)
        else:
            area=((U-v-first)*(V-r)+first*(Y-r))/((1-v)*(1-r))
        widths[i,j,k]=max(0,area)*(1 if k else (W-w)/(1-w))
    pure=((U-first)*V+first*Y)*W
    assert check.cell(z,caps,*entry)==(1-U,tuple(widths[k] for k in octets.bits),pure,0)
    return 1-U,widths,pure,Q()


def main():
    grouped=Counter()
    for q,r,j in product(range(4),range(3),range(9)):
        def flip(t):
            return t^2 if q==2 and t%2==0 else t
        def tern(h):
            return ((h-r)*(1 if (j-r)%3!=2 else -1))%3+3*((h//3-j//3)%3)
        assert flip(1)==1 and flip(3)==3 and tern(r)%3==0 and tern(j) in (0,1)
        for move,depth,n in ((flip,(2,4,8,16),16),(tern,(3,9),9)):
            assert all(((i-h)%d==0)==((move(i)-move(h))%d==0)
                       for i,h,d in product(range(n),range(n),depth))
        for letter in ("AX" if q==3 else "A"):
            grouped[str(flip(q))+"BC"[tern(j)]+letter]+=1
    assert set(grouped)==set(check.tags)
    print("placements",4*3*9,"comparisons",len(grouped))
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    expected=[]
    support=Counter()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[(k,w) for k,w in cert if k[0]=="p"]
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            r=check.ratio(key)
            if z>=2:
                assert not r
                continue
            support[z,r]+=1
            if r:
                v=Q(200,1000-d)
                assert ((4-r)*v+r*v/5)/4==Q(5-r,5)*v
                for t in range(u,16,2**(l-1)):
                    for j in range(9):
                        a,b,c,lost=counts(z,t,j,tag)
                        assert r<=lost and a>=d
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*other in rows]
        print(mode,min((int(r),t) for t,n,*c,r in rows))
        assert all(int(r)>0 for t,n,*c,r in rows)
    print("PASS")


if __name__=="__main__":
    main()
