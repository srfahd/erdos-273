"""Independent coefficients, projections, direction increments and ternary orbits."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from same150W import audit as previous
from thirdX import audit as right
from octQ0 import audit as octets
from all296DV import intervals
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-2]
    q,i,h,y,e,j=tag
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2),112:(2,0)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,198,210,330,336,378,396,462)})
    zones[240]={0,4}
    binary[250]=(2,0)
    zones[270]={1,3,5}
    if i!='9':binary[112]=(16,2*int(i))
    if e!='9':binary[396]=(4,2*int(e))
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
    i,h,y,e,u=map(int,tag[1:])
    dest[250]=(0,0)
    if i!=9:dest[112]=(2*i,0)
    if h!=9:dest[378]=(0,1+3*h)
    if y!=9:dest[198]=(0,1+3*y)
    if u!=9:
        assert e!=9
        dest[396]=(2*e,1+3*u)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,min(4,low.count(7)),low.count(11),z
    assert result==check.position(z,t,j,0,code[14:])
    if z:assert check.tariff(z,t,j,0,code[14:])==(total-8,*result[1:3],0,False,True)
    return result


@cache
def direct(z,caps,entry):
    if not z:return previous.direct(z,caps,entry)
    a,b,c,s=entry
    H,T,P=right.coefficients(1,caps,a,b,c,0,True)
    U=1-H
    d,e,f=caps
    v=Q(200,1000-d)
    V=lambda n:min(1,Q(1000*(7-b-n),7*(1000-e)))
    W=lambda n:min(1,Q(1000*(11-c-n),11*(1000-f)))
    target=max(v/5,min(v,Q(a+200-d,1000-d)))
    credit=(U-v)*(1-W(0))*(1-V(0))+(v-target)*(1-W(1))*(1-V(0))
    credit+=target*((1-W(0))*(1-V(2))+(W(0)-W(1))*(1-V(0)))
    assert check.cell(z,caps,*entry)==(H,T,P,credit)
    return H,dict(zip(octets.bits,T)),P,credit


def placements():
    counts=Counter()
    for q,i,h,y,e,j in product(range(4),range(8),range(9),range(3),range(2),range(3)):
        # Permute the two even quarters before swapping sibling eighths.
        swap=(q==2 or q==3 and i%4==2)
        def flip(t):
            if swap and t%2==0:t^=2
            if i>=4 and t%4==((i^2 if swap and i%2==0 else i)%4):t^=4
            return t
        Q,I=flip(q)%4,flip(i)%8
        assert flip(1)%4==1 and flip(3)%4==3
        assert all((flip(t)-t)%2==0 for t in range(8))
        assert all(((a-b)%d==0)==((flip(a)-flip(b))%d==0)
                   for a,b,d in product(range(8),range(8),(2,4,8)))
        # Permute thirds other than that of 126, then shift ninths
        # inside the resulting third to normalize the location of 378.
        change=(h%3==2 or h%3==0 and y==2)
        Y,J=((-y)%3,(-j)%3) if change else (y,j)
        H=(-h)%3 if change else h%3
        assert H in (0,1) and (H or Y in (0,1))
        assert (Y==J)==(y==j)
        raw=(Q,I,H,Y,e,J)
        choices=[tag for tag in check.lists if all(a==int(b) or b=='9' for a,b in zip(raw,tag))]
        assert len(choices)==1,(raw,choices)
        counts[choices[0]]+=1
    assert set(counts)==set(check.lists)
    print("placements",sum(counts.values()),"tags",len(counts))



def run():
    placements()
    check.install()
    intervals.verify_types()
    octets.geometry=previous.previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=charges=0
    records=Counter()
    support=Counter()
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[(k,w) for k,w in cert if k[0]=="p"]
        charges+=intervals.audit(keys,code,check.allowed,check.tariff)
        records.update(k[0] for k,v in cert)
        for key,w in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            flag,zone,job=check.request(key,code,check.cut)
            assert z==zone
            i,h,y,e,j=map(int,tag[1:])
            fullrows=set(range(1,243,3))
            base={r for r in fullrows if r%9==1}
            extra={r for r in fullrows if (r-1)%27==3*h}
            low={r for r in fullrows if (r-1)%9 in (3*y,3*j)}
            pair=int(len(low)==54 and l>=2 and u%2==e)
            assert flag==(pair+2*int(len(base|extra)==36) if z else 0)
            assert not flag or job[-1][0]==job[-1][1]
            support[z]+=1
            if z==0:
                v=Q(200,1000-d)
                assert 3*v+v/5==4*(4*v/5)
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("rates",intervals.direct.cache_info().misses*len(intervals.check.types),"direction increments",charges)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*other in rows]
        print(mode,min((int(r),t) for t,n,*c,r in rows))
        assert all(int(r)>0 for t,n,*c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
