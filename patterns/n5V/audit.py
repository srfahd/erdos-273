"""Audit transport, compressed prices, physical charges and lift interpolation."""
from collections import Counter
from functools import cache
from itertools import product, permutations

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
from fifth180V import audit3
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def cases():
    codes=Counter()
    for row,u in product(range(9),range(0,8,2)):
        image=[(i^u if i%2==0 else i) for i in range(16)]
        assert image[u]==0
        assert all(image[k]==k for k in range(1,16,2))
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                  for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        tag="C" if row%3 else "B"
        code=check.prev.code_for(tag+"30")
        assert check.prev.allowed(270,4,code,None,check.cut)
        assert check.prev.allowed(88,6,code,None,check.cut)
        assert check.prev.allowed(112,0,code,None,check.cut)
        assert code[4:7]==(0,0,0) and code[0]!=code[1]
        codes[tag]+=1
    assert set(codes)=={"B","C"}
    print("placements",sum(codes.values()),"cases",sorted(codes.items()))


def test_lifts(key,code):
    _,z,l,u,d,e,f,order=key
    if z!=0:return 0
    known=[70,100,150]
    dep=check.core.mixed
    assert set(known)<=set(dep)
    assert dep[70]==(1,0,1,1,0)
    assert dep[100]==(2,0,2,0,0)
    assert dep[150]==(1,1,2,0,0)
    assert l>=2
    r=check.request(key,code,check.cut)[0]
    assert r in (1,2)
    for t in range(u,8,2**(l-1)):
        a,b,c=previous.counts(z,t,0,code[-1])
        assert d<=a
        for first,second in permutations(range(5),2):
            free={y for y in range(5) if y!=first and (t%2==0 or y!=second)}
            assert len(free)==5-r
            for power in {x[2] for x in dep.values()}:
                if power<1:continue
                rate=Q(1,5**power)
                for meet in (min,max):
                    lhs=4*meet(Q(len(free),25),rate)
                    rhs=(4-r)*meet(Q(1,5),rate)+r*meet(Q(1,25),rate)
                    assert lhs==rhs
    return 1


@cache
def direct(z,caps,entry):
    if z!=0:return previous.previous.direct(z,caps,entry)
    a,b,c = entry
    v,r,s = (Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    A = 1-v,1-r,1-s
    U = min(Q(1),5*v*(1-Q(min(a,800),1000)))
    V = min(Q(1),r*(7-b))
    W = min(Q(1),s*(11-c))
    Y = min(Q(1),r*(7-b-1))
    lifts=4 if a==448 else 3
    remaining=max(Q(),(Q(1000-a,200)-Q(lifts,5))*v)
    T=U-remaining
    widths = {}
    for key in octets.bits:
        i,k,m = key
        if not A[0] or not A[1]:
            xy = Q(1)
            if not i and A[0]:
                xy *= (U-v)/A[0]
            if not k and A[1]:
                xy *= (V-r)/A[1]
        elif k:
            xy = Q(1) if i else (U-v)/A[0]
        elif i:
            xy = (V-r)/A[1]
        else:
            xy = max(Q(),(U-v)*(Y-r)+(remaining-v)*(V-Y))/(A[0]*A[1])
        widths[key] = xy if m or not A[2] else xy*(W-s)/A[2]
    pure = (remaining*V+T*Y)*W
    assert check.cell(z,caps,a,b,c)==(
        1-U,tuple(widths[k] for k in octets.bits),pure,Q())
    return 1-U,widths,pure,Q()


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.prev.t
    octets.counts=previous.counts
    octets.direct=direct
    cases()
    print("region 3 masks and rank pairs",sum(audit3.audit_masks().values()),audit3.audit_ranks())
    records=Counter()
    locations=full=0
    expected=[]
    for tag,cert in check.weights().items():
        code=check.prev.code_for(tag+"30")
        locations+=previous.directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            previous.previous.strips(key,code)
        expected.append((tag,len(keys)))
        print(tag,len(keys),"shortened",sum(test_lifts(k,code) for k in keys))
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
