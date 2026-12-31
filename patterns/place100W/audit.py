"""Reconstruct the physical marks and compressed lengths."""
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
    q,path,d,third,omit=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    binary[250]=(2,0)
    zones[270]={0}
    if path in "01":
        binary[280]=(2,0)
        zones[420]=zones[240]={0,4}
        zones[336]=zones[378]={4}
        zones[330]={4}
        zones[198]={0,1,2,3,5} if d=="X" else {4}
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
          60:(0,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0)}
    dest[270]=dest[250]=(0,0)
    dest[378]=(0,1+3*int(tag[1]))
    if tag[3]!="9":dest[198]=(0,1+3*int(tag[3]))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    if t%4==int(tag[-1]):active.discard(150)
    overlap=0
    if {150,270}<=active and (tag[2]=="6" and 60 in active or tag[2]=="4" and 40 in active):
        active.remove(270)
        overlap=200
    low=[gcd(m,385**3) for m in active]
    total=sum(1000//w for w in low if w%5==0)
    result=total,low.count(7),low.count(11),int(100 in active and (z==1 or 150 in active)),overlap,z,0
    assert result==check.position(z,t,j,0,code[14:])
    return result


from cut100W.audit import direct


def run():
    check.install()
    tags=Counter()
    for q,r,s in product(range(4),range(3),(0,2,3)):
        def flip(t):
            return t^2 if (s==2 or s==3 and q==2) and t%2==0 else t
        assert flip(1)==1 and flip(3)==3
        assert all((i-j)%d==0 if (flip(i)-flip(j))%d==0 else (i-j)%d!=0
                   for i,j,d in product(range(16),range(16),(2,4,8,16)))
        for u,y in product(range(9),range(-1,3)):
            # Use a reflection if the first nonzero relative third is 2.
            reverse=(u-r)%3==2 or ((u-r)%3==0 and y>=0 and (y-r)%3==2)
            def move(j):
                row=(j%3-r)%3
                if reverse:row=(-row)%3
                return 3*((j//3-u//3)%3)+row
            assert move(r)%3==0 and move(u) in (0,1)
            assert all((i-j)%d==0 if (move(i)-move(j))%d==0 else (i-j)%d!=0
                       for i,j,d in product(range(9),range(9),(3,9)))
            for d in ("X" if y<0 else "46"):
                tag=str(flip(q))+str(move(u))+d+("9" if y<0 else str(move(y)%3))+str(flip(s))
                tags[tag]+=1
    assert set(tags)==set(check.tags)
    print("placements",sum(tags.values()),"tags",len(tags))
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            zone,depths,job=check.request(key,code,check.cut)
            assert z==zone
            hits=[t for t in range(u,8,2**(l-1))]
            size=sum(z or t%4!=int(tag[-1]) for t in hits)
            support[z,depths]+=1
            if not depths:
                assert not size and order[-1]==150
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if size<len(hits):assert z==0 and ((depths,l,u) in (((1,2),1,0),((3,),2,int(tag[-1])%2)))
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("support",sorted(support.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,b,c,r in rows]
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
        assert all(int(r)==int(b)+int(c)>0 for t,n,b,c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
