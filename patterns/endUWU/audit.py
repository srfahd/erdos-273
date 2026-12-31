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
    y,i,h,p,s=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,6),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    binary[250]=(2,0)
    zones[270]={0}
    binary[280]=(8,2*int(i))
    binary[420]=(4,0)
    zones[240]={0,4}
    zones[420]={4}
    if h=="X":
        zones[396]=set(range(6))-{4}
    else:
        zones[396]={4}
        binary[396]=(4,2*int(h))
    zones[198]=zones[330]=zones[336]=zones[378]={4}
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
          60:(0,0),66:(0,1),88:(6,0),100:(2,0),126:(0,1),150:(0,0)}
    dest[270]=dest[250]=(0,0)
    dest[378]=(0,4)
    dest[198]=(0,1+3*int(tag[0]))
    if tag[2]!="X":dest[396]=(2*int(tag[2]),1+3*int(tag[3]))
    active={m for m,(x,y) in dest.items()
            if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    omitted=150 in active and t%4==int(tag[-1])
    if omitted:
        active.remove(150)
    low={n:gcd(n,385**3) for n in active}
    overlap=lost=0
    if not omitted:
        # Encode the named digits of 10,30,W,F,U in that order.
        # The second digits of the two lifts are independent.
        residues={10:0,30:1,40:2,60:2,150:3,100:4,270:4}
        covered=set()
        for n,r in residues.items():
            if n not in active:
                continue
            pts=set(range(r,25,low[n]))
            overlap+=40*len(covered & pts)
            covered.update(pts)
        lost=min(4,len(covered & set(range(4,25,5))))
        assert overlap==40*int({270,100}<=active)
    total=sum(1000//w for w in low.values() if w%5==0)
    b,c=(list(low.values()).count(p) for p in (7,11))
    hit420=2*t%4==0 and z==1
    hit280=2*t%8==2*int(tag[1])
    hit=min(1,int(hit420)+int(hit280))
    result=total-overlap,b,c,lost,overlap,z,hit
    assert result==check.position(z,t,j,0,code[14:])
    return result


from cut100W.audit import direct


def run():
    check.install()
    tags=Counter()
    # Enumerate native residues after fixing 40, 88, 126, 270, 378 and 420.
    for s,r198,r280,r396 in product((0,3),range(18),range(8),range(36)):
        if r198%6!=4 or r198%9==1 or r280%4!=0:
            continue
        y=(r198%9-1)//3
        i=r280//2
        if r396%6==4:
            h=r396//2%2
            p=(r396%9-1)//3
            arm=str(h)+str(p)
        else:
            arm="X9"
        tags[str(y)+str(i)+arm+str(s)]+=1
    assert len(check.tags)==len(tags)==56 and set(tags)==set(check.tags)
    assert all(n==(30 if tag[2]=="X" else 1) for tag,n in tags.items())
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
        for z,i,j in product(range(2),range(16),range(9)):
            counts(z,i,j,tag)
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
            should_union=(z==1 and tag[2]!="X" and tag[0]!=tag[3]
                          and all(t%2==int(tag[2]) for t in hits))
            assert (depths==(99,))==should_union
            if should_union:
                assert sum(str(j%3) in (tag[0],tag[3]) for j in range(9))==6
            elif not depths:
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
