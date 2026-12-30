"""Independent check of the two rank-zero strips, projections and capacities."""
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


def cases():
    codes=Counter()
    for zone,j,q,i,slot in product((0,1),range(9),(0,2,3),range(0,8,2),range(32)):
        if zone and q!=3:continue
        letter="L" if zone==0 else "C" if j%3 else "B"
        even=i if q==3 else q+(i&4)
        split=zone==0 and q==3
        inside=split and slot%8==6
        move=(slot//2)^3 if inside else 0
        assert move%4==0
        image=[t^(even if not t%2 else move if t%4==3 else 0) for t in range(16)]
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                   for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        assert image[1]==1 and image[i] in (0,2)
        assert not inside or image[slot//2]==3
        tag=letter+str(image[q]%4)+str(image[i])
        if split:tag+=("i" if inside else "o")
        code=check.code_for(tag)
        assert (code[0]==code[1])==(zone==0)
        assert check.allowed(352,slot if slot%2 else 2*image[slot//2],code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(code):
    n=previous.directions(code)
    for m in set(check.core.mixed) | set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352 and code[-2]=="L30i":assert actual=={6}
        elif m==352 and code[-2]=="L30o":assert actual==set(range(16))-{6,14}
        else:assert actual=={r for r in range(g) if check.prev.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c=previous.counts(z,t,j,code[-1])
    c+=int(tag=="L30i" and 2*t%32==6)
    single=(2*t-2)%gcd(40,32)==0
    assert (a,b,c,single)==check.position(z,t,j,0,code[14:])
    return a,b,c,single


@cache
def direct(z,caps,entry):
    a,b,c,single=entry
    if z==1:assert caps[0]==208<=a
    D=previous.previous.direct(0 if single else z,caps,(a,b,c))
    H,widths,pure,s=D
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,s)
    return D


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    if z!=1:return
    _,_,(plus,plain)=check.request(key,code,check.cut)
    v=Q(200,1000-d)
    rows=[]
    for j in range(9):
        row=[]
        for t in range(u,8,2**(l-1)):
            a,b,c,single=counts(z,t,j,code[-2])
            U=min(Q(1),5*v*(1-Q(a,1000)))
            assert U>=v
            for digits in ({0,1},{1,2},{1,3},{1,4}):
                left=digits-{1} if single else digits
                assert len(left)==2-int(single)
            T=min(U,len(left)*v)
            row.append((T-v,U-T))
        rows.append(row)
    for a in range(l,5):
        ranks=[min(4,4-i.bit_length()) for i in range(len(rows[0]))]
        for k in (0,1):
            ordered=[sorted((v[k] for v in row),reverse=True) for row in rows]
            cols=[sorted(col,reverse=True) for i,col in enumerate(zip(*ordered)) if ranks[i]==a]
            assert cols and all(col[0]==col[2] for col in cols)
            for b in (0,1):
                avg=octets.mean([x for col in cols for x in (col[3:] if b else col[:3])])
                observed=plain[b][a-1] if k else 1-v-plus[b][a-1]
                assert avg==observed


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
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
        if tag[0]=="L":previous.previous.overlap(cert)
        expected.append((tag,len(keys)))
        print(tag,len(keys),"region 1",sum(k[1]==1 for k in keys))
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
