"""Reconstruct the physical counts, binary transports, projections and strips."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from union198 import audit as previous
from octQ0 import audit as octets
from fifth180V import audit3

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    case=code[-1]
    h=int(case[1])
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2),250:(2,0),280:(2,0),420:(2,0)}
    zones = {m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,198,210,330,378,396)})
    zones[270]={0} if case[3]=="L" else {4}
    if len(case)>4:binary[88]=(8,2*int(case[-1]))
    if "X" in case:binary[112]=(16,0)
    target=code[7]
    mod,residue={112:(4,0),240:(2,0),336:(12,4),462:(6,4),600:(2,0)}[target]
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(zones) | {target} <= labels
    total=0
    for m in sorted(labels):
        g=gcd(144,m)
        d,a=binary.get(m,(1,0))
        expected={x%g for x in range(a,144,d) if x%6 in zones.get(m,range(6))
                  and (m!=target or x%mod!=residue)}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,"555T")}
        total+=g
    return total


def cases():
    codes=Counter()
    for bit,zone,row,quarter,m in product((0,1),(0,4),range(9),range(4),(112,240,336,462,600)):
        if bit==0 and zone==0 and m==600:continue
        s = "L" if zone==0 else "C" if row%3 else "B"
        q=0 if quarter==2 else quarter
        split=((not bit and not zone and m in (112,240,336))
               or (bit and m==600) or (bit and not zone and m==336))
        tag=f"1{bit}1{s}{q if split else ''}-{m}"
        code=check.code_for(tag)
        assert code[7]==m
        assert check.allowed(270,zone,code,None,check.cut)
        assert check.allowed(88,2*q,code,None,check.cut)
        assert code[4:7]==(0,0,0)
        assert (code[0]==code[1])==(bit and zone==0)
        mark=tag in ("101L3-336","111L3-600")
        assert ("X" in code[-1])==mark
        if mark:
            assert quarter==3
            for u in range(0,8,2):
                flip=u
                # Preserve all odd eighths. XOR transports the chosen
                # even eighth to zero and preserves every binary prefix.
                image=[(i^flip if i%2==0 else i) for i in range(16)]
                assert image[u]==0
                assert all(image[i]==i for i in range(1,16,2))
                assert all((a-b)%n==0 if (image[a]-image[b])%n==0 else (a-b)%n!=0
                           for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
                assert check.allowed(112,2*image[u],code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.tags) and len(codes)==len(check.tags)
    print("placements",sum(codes.values()),"cases",len(codes))


@cache
def geometry(z,l,u):
    if (z,l,u)==(3,1,3):
        model=check.weighted3
        shape,fees=check.core.geometry(z,l,u,check.cut)
        assert shape==model.SHAPE
        assert all(check.core.up(model.pure(m))==p for m,p in fees.items())
        assert check.core.refined_profile(shape)==model.PROFILE
        assert check.core.grid(z,l,u)==check.core.grid(z,l,0)
        return
    previous.previous.geometry(z,l,u)


@cache
def counts(z,t,j,tag):
    a,b,c=previous.counts(z,t,j,tag)
    if "X" in tag and 2*t%gcd(112,32)==0:b+=1
    assert (a,b,c)==check.position(z,t,j,0,(tag,))
    return a,b,c


def run():
    check.install()
    octets.geometry=geometry
    octets.check=check.t
    octets.counts=counts
    octets.direct=previous.direct
    cases()
    print("region 3 masks and rank pairs",sum(audit3.audit_masks().values()),audit3.audit_ranks())
    records=Counter()
    locations=full=0
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            previous.strips(key,code)
        if code[-1].startswith("111L"):
            previous.overlap(cert)
        expected.append((tag,len(keys)))
        print(tag,len(keys),sum(k[1]==1 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,r in rows]
        print(mode,min((int(r),t) for t,n,r in rows))
        assert all(int(r)>0 for t,n,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
