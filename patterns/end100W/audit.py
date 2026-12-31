"""Reconstruct the physical marks and recompute the shortened interval."""
from collections import Counter
from functools import cache
from itertools import product

if __package__:
    from . import check
else:
    import check
from cut100W import audit as previous
octets,Q=previous.octets,check.Q
if not __debug__:raise RuntimeError('Assertions required')


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c,k,s,r,p=previous.counts(z,t,j,code[-2])
    lost=t%2 if z else (1,0,1,2)[t%4]
    expected=a,b,c,lost,0,z,0
    assert (s,r,p)==(0,z,0)
    assert expected==check.position(z,t,j,0,code[14:])
    return expected


@cache
def credit(z,caps,entry,r):
    if not r:return previous.direct(z,caps,entry)[3]
    a,b,c,k,s,mark,p=entry
    d,e,f=caps
    assert not (z or s or mark or p) and d<=488<=a and k==r
    v=Q(200,1000-d)
    U=max(v,min(Q(1),Q(1000-a,1000-d)))
    T=v*(5-k)/5
    B=lambda n:max(Q(),1-Q(1000*(7-n),7*(1000-e)))
    C=max(Q(),1-Q(1000*(11-c),11*(1000-f)))
    return C*((U-T)*B(b)+T*B(b+1))


def orbits():
    tags=Counter()
    for q,j,y in product(range(4),range(-1,9),range(3)):
        u=j%3
        if u==2 or u==0 and y==2:
            u,y=(-u)%3,(-y)%3
        tags[("0" if q==2 else str(q))+("X9" if j<0 else str(u)+str(y))]+=1
    assert set(tags)==set(check.tags)
    print("placements",sum(tags.values()),"tags",len(tags))


def run():
    check.install()
    orbits()
    octets.geometry=previous.previous.geometry
    octets.check=check.t
    octets.direct=previous.direct
    full=locations=0
    records=Counter()
    support=Counter()
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=previous.directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            if z>=2:continue
            r,(zone,depths,job)=check.request(key,code,check.cut)
            assert z==zone
            ts=range(u,16,2**(l-1))
            hits=range(u,8,2**(l-1))
            size=sum(z or t%4!=1 for t in hits)
            support[z,depths,r]+=1
            if not depths:
                assert not size and order[-1]==150
            else:
                assert sum(min(len(hits),2**(4-h)) for h in depths)==size*len(depths)
                if size<len(hits):assert z==0 and ((depths,l,u) in (((1,2),1,0),((3,),2,1)))
            want=0 if z or any(t%4==1 for t in ts) else 2 if all(t%4==3 for t in ts) else 1
            assert want==r
            val=sum(credit(z,(d,e,f),counts(z,t,j,tag),r) for t in ts for j in range(9))
            assert val/864==check.saving(key,code)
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
