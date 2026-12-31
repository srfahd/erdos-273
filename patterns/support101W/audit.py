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
    q,i=int(case[-1]),int(case[-2])
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
              88:(8,2*q),100:(4,2),112:(16,2*i),240:(2,0),250:(2,0),
              280:(2,0),336:(4,0),420:(2,0)}
    if code[-2]!=9: binary[336]=(16,2*code[-2])
    zones = {m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,198,210,330,336,378,396,462)})
    zones[270]={0} if case[3]=="L" else {4}
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(zones) <= labels
    total=0
    for m in sorted(labels):
        g=gcd(144,m)
        d,a=binary.get(m,(1,0))
        expected={x%g for x in range(a,144,d) if x%6 in zones.get(m,range(6))}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,"555T")}
        total+=g
    return total


def cases():
    codes=Counter()
    for row,third,quarter,u,v in product(range(9),range(3),range(4),range(0,8,2),range(0,8,2)):
        s="L"
        q=quarter if quarter%2 else 0
        flip=u if quarter%2 else quarter+(u&4)
        image=[(i^flip if i%2==0 else i) for i in range(16)]
        if q==3 and image[v]==6:
            image=[x^4 if x%4==2 else x for x in image]
        i=image[u]
        k=image[v] if q==3 else 9
        assert i in (0,2) and image[quarter]%4==q
        assert all(image[k]==k for k in range(1,16,2))
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                  for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        tag=f"{s}{q}{i}{k}"
        code=check.code_for(tag)
        assert check.allowed(270,0,code,None,check.cut)
        assert check.allowed(88,2*q,code,None,check.cut)
        assert check.allowed(112,2*i,code,None,check.cut)
        r=next(r for r in range(48) if r%16==2*image[v] and r%6==4)
        assert check.allowed(336,r,code,None,check.cut)
        assert code[0:3]==(1,0,1)
        codes[tag]+=1
        if q==3:codes["L309"]+=1
    assert set(codes)==set(check.cases) and len(codes)==len(check.cases)
    print("uses",sum(codes.values()),"cases",sorted(codes.items()))


@cache
def geometry(z,l,u):
    if (z,l,u)==(3,1,3):
        model=check.m.weighted3
        shape,fees=check.core.geometry(z,l,u,check.cut)
        assert shape==model.SHAPE
        assert all(check.core.up(model.pure(m))==p for m,p in fees.items())
        assert check.core.refined_profile(shape)==model.PROFILE
        assert check.core.grid(z,l,u)==check.core.grid(z,l,0)
        return
    previous.previous.geometry(z,l,u)


@cache
def counts(z,t,j,tag):
    slot,tag=tag
    a,b,c=previous.counts(z,t,j,tag)
    if 2*(t-int(tag[-2]))%gcd(112,32)==0:b+=1
    if slot!=9 and 2*(t-slot)%gcd(336,32)==0 and (3*j+z-1)%gcd(336,27)==0:b+=1
    assert (a,b,c)==check.position(z,t,j,0,(slot,tag))
    return a,b,c


def run():
    check.install()
    octets.geometry=geometry
    octets.check=check.m.t
    octets.counts=lambda z,t,j,tag:counts(z,t,j,(code[-2],tag))
    from meetDistinctV.audit import direct
    from meetDistinctV.reviewMeet import test
    octets.direct=direct
    cases()
    print("region 3 masks and rank pairs",sum(audit3.audit_masks().values()),audit3.audit_ranks())
    locations=full=0
    expected=[]
    profiles=set()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            previous.strips(key,code)
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])))
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",locations,"cells",full)
    print("event profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in sorted(profiles)))
    results=[]
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,r,f in rows[:7]]
        assert all(int(r)<0 and (int(f)>0)==(t!='L309') for t,n,r,f in rows[:7])
        assert rows[44]==['compulsory','25']
        short={(t,int(n)):(int(d),*map(int,r)) for t,n,d,*r in rows[8:44]}
        assert set(short)==set(product(check.cases[:4],check.axes))
        whole={int(n):(int(d),*map(int,r)) for n,f,d,*r in rows[46:-1] if int(f)>0}
        assert len(whole)==25 and rows[-1]==['PASS']
        for n in check.axes:
            def group(r,T):return r%T[0] in T[1:]
            for r in range(gcd(n,144)):
                assert group(r,whole[n])==any(group(r,short[t,n]) for t in check.cases[:4])
        results.append((short,whole))
        print(mode,min((int(f),int(n)) for n,f,d,*r in rows[46:-1]))
    assert results[0]==results[1]
    print("PASS")


if __name__=="__main__":run()
