"""Reconstruct the physical marks with 270 by 42 and full ternary support of 70."""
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
from even250FV.audit import direct
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    q,path,_=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*int(q)),100:(4,2),250:(2,int(path=="3"))}
    binary.update({112:(16,0),240:(2,0),280:(2,0),420:(2,0)})
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210,270,330,378)})
    n=0
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        k,i=binary.get(m,(1,0))
        expected={t%g for t in range(i,144,k) if t%6 in zones.get(m,range(6))}
        assert actual==expected
        n+=g
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    dest={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
          60:(2,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0),
          270:(0,1 if tag[2]=="B" else 4)}
    if tag[1]!='3':dest[250]=(0,0)
    dest[112]=(0,0)
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    dropped=(tag[1]=="W" and 40 in active) or (tag[1]=="S" and 60 in active)
    if dropped:active.remove(250)
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),8*int(dropped),False,t%2,tag
    assert result==check.position(z,t,j,0,code[14:])
    return result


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
    for p,i,j,e in product(range(125),range(3),range(9),(0,2,4,6)):
        if p%5==4 and p%25 not in (4,9):continue
        if p%5==2:path="W"
        else:path="S"
        if path=="S":assert p%5 in (0,1,3) or p%25 in (4,9)
        def image(t):
            return t if t%2 else t^e
        assert image(e)==0 and image(1)==1 and image(3)==3
        assert {image(t) for t in range(8)}==set(range(8))
        for t in range(8):
            assert image(t)%2==t%2 and image(t^4)==image(t)^4
        tag="3"+path+("B" if i==j%3 else "C")
        cases[tag]+=1
    assert set(cases)==set(check.tags)
    print("placements",sorted(cases.items()))
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        assert code[0]!=code[1]
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            cap,(zone,r,job)=check.request(key,code,check.cut)
            if not z and l>=3 and u%4==1:
                assert cap==120 and d<800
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
                        assert value==y*w*(1 if i else -Q(80,800-d)),(k,l,bits,value)
            else:assert cap==0
            assert z==zone and l>=2
            support[z,r]+=1
            for t in range(u,8,2**(l-1)):
                cells=[counts(z,t,j,tag) for j in range(9)]
                assert not any(row[4] for row in cells)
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
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
