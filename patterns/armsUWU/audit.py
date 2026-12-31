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
    q,h,y,zone,half,u,omit=code[-2]
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
            88:(8,2*int(q)),100:(4,2)}
    zones={m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,210)})
    binary[250]=(2,0)
    zones[270]={0}
    binary[280]=(2,0) if u=="9" else (8,2*int(u))
    binary[420]=(4,2*int(half))
    zones[240]={0,4}
    zones[420]={4*int(zone)}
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
          60:(0,0),66:(0,1),88:(2*int(tag[0]),0),100:(2,0),126:(0,1),150:(0,0)}
    dest[270]=dest[250]=(0,0)
    dest[378]=(0,1+3*int(tag[1]))
    dest[198]=(0,1+3*int(tag[2]))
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
    addr=next(i for i in range(12) if i%2==0 and i%3==int(tag[3]) and i%4==2*int(tag[4]))
    hit=int((2*t-addr)%4==0 and (z-addr)%3==0)
    hit=max(hit,int(tag[5]!="9" and (2*t-2*int(tag[5]))%8==0))
    result=total-overlap,b,c,lost,overlap,z,hit
    assert result==check.position(z,t,j,0,code[14:])
    return result


from cut100W.audit import direct


def run():
    check.install()
    tags=Counter()
    residue=Counter()
    for q,r,s in product((3,),range(3),(0,2,3)):
        def flip(t):
            return t^2 if (s==2 or s==3 and q==2) and t%2==0 else t
        assert flip(1)==1 and flip(3)==3
        assert all((i-j)%d==0 if (flip(i)-flip(j))%d==0 else (i-j)%d!=0
                   for i,j,d in product(range(16),range(16),(2,4,8,16)))
        for u,y in product(range(9),range(3)):
            # Use a reflection if the first nonzero relative third is 2.
            reverse=(u-r)%3==2 or ((u-r)%3==0 and y>=0 and (y-r)%3==2)
            def move(j):
                row=(j%3-r)%3
                if reverse:row=(-row)%3
                return 3*((j//3-u//3)%3)+row
            assert move(r)%3==0 and move(u) in (0,1)
            assert all((i-j)%d==0 if (move(i)-move(j))%d==0 else (i-j)%d!=0
                       for i,j,d in product(range(9),range(9),(3,9)))
            for addr in range(0,12,2):
                if addr%3==2:
                    continue
                for u280 in range(4):
                    x,h,p,v,w,i,a=flip(q),move(u),move(y)%3,addr%3,addr//2%2,flip(u280),flip(s)
                    tag="".join(map(str,(x,h,p,v,w,i,a)))
                    whole=tag[:5]+"9"+tag[-1]
                    if (v,w)==(1,0) and h==1 and p!=0 and i%2==0:
                        assert tag not in check.tags and whole not in check.tags
                        residue[tag]+=1
                    else:
                        assert (tag in check.tags)+(whole in check.tags)==1
                        tags[tag if tag in check.tags else whole]+=1
    assert set(residue)=={"31"+y+"10"+i+s for y in "12" for i in "02" for s in "03"}
    assert len(check.tags)==len(tags)==50 and set(tags)==set(check.tags)
    assert sum(tags.values())+sum(residue.values())==3888
    print("placements",sum(tags.values()),"tags",len(tags))
    print("remaining",sum(residue.values()),"tags",sorted(residue))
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
