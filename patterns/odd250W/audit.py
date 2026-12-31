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
    binary[250]=(2,1)
    zones[270]={0,4}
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


from gap150W.audit import direct


def placements():
    from gap150W import audit
    original=audit.check
    try:
        audit.check=check
        audit.placements()
    finally:
        audit.check=original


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
