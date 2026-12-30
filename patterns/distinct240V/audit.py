"""Independent projections, capacities, strip sorting and pair envelopes."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if __package__:
    from . import check
else:
    import check
from leftDigitsV import audit as other
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def cases():
    codes=Counter()
    for i,slot,x in product(range(0,8,2),range(3,16,4),range(8)):
        image=[t^(i if t%2==0 else slot^3 if t%4==3 else 0) for t in range(16)]
        if image[x] in (5,6):
            image=[v^4 if v%4==image[x]%4 else v for v in image]
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert image[1]%4==1 and image[i]==0 and image[slot]==3
        tag=str(image[x]%8)
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352:assert actual=={6}
        elif m==240:assert actual=={r for r in range(4,48,6) if r//2%8==int(code[-2])}
        else:assert actual=={r for r in range(g) if check.prev.prev.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c=previous.counts(z,t,j,code[-1])
    s=200*int(not z and not j and (2*t-2)%8==0)
    if z==1 and (2*t-2*int(tag))%gcd(240,32)==0:a+=200
    c+=int(2*t%32==6)
    result=(a-s,b,c,s,t%2)
    assert result==check.position(z,t,j,0,code[14:])
    return result


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    if not z:
        assert check.request(key,code,check.cut)[0]==(u%2==1)
    if z!=1:return
    omit,(region,raw,(plus,plain))=check.request(key,code,check.cut)
    assert not omit and region==1
    v=Q(200,1000-d)
    ts=range(u,8,2**(l-1))
    pairs=[]
    for t in ts:
        U=1-other.direct(1,(d,e,f),counts(1,t,0,code[-2]))[0]
        T=min(2*v,U)
        pairs.append((T-v,U-T))
    for a in range(l,5):
        ranks=[min(4,4-i.bit_length()) for i in range(len(ts))]
        for k in (0,1):
            values=sorted((r[k] for r in pairs),reverse=True)
            mean=octets.mean([x for r,x in zip(ranks,values) if r==a])
            for b in (0,1):assert mean==(plain[b][a-1] if k else 1-v-plus[b][a-1])


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=other.direct
    cases()
    full=locations=0
    records=Counter()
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
            strips(key,code)
        expected.append((tag,len(keys)))
        print(tag,len(keys),"region 1",sum(k[1]==1 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("profiles",len(other.profiles),"endpoints",sum(other.reviewMeet.test(*p)[0] for p in other.profiles))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
