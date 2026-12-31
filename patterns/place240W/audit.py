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
from quarterDistinctV.audit import geometry

if not __debug__:
    raise RuntimeError("Enable assertions")



def directions(code):
    case=code[-1]
    q,i=int(case[-1]),int(case[-2])
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
              88:(8,2*q),100:(4,2),112:(16,2*i),240:(2,0),250:(2,0),
              280:(2,0),336:(4,0),420:(2,0)}
    e=code[-3]
    binary[240]=(4,0) if e==8 else (16,2*e)
    zones = {m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,198,210,330,336,378,396,462)})
    zones[270]={0}
    zones[240]={4}
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(zones) <= labels
    total=0
    for m in sorted(labels):
        g=gcd(144,m)
        d,a=binary.get(m,(1,0))
        expected={x%g for x in range(a,144,d) if x%6 in zones.get(m,range(6))}
        if m==352 and (q,e)==(3,1):expected={x for x in expected if x%8!=6}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,"555T")}
        total+=g
    return total



@cache
def transport(q,u,v):
    # The odd sibling exchanges move 240 to 1 or 3 if it is on that half.
    flip=u if q%2 else q+(u&4)
    image=[(i^flip if i%2==0 else i) for i in range(16)]
    if image[v]%8==6 and q==3 or image[v]%8 in (5,7):
        image=[x^4 if x%4==image[v]%4 else x for x in image]
    assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
               for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
    assert image[1]%4==1 and image[3]%4==3
    return image


def cases():
    codes=Counter()
    left=0
    for row,third,q,u,v,s in product(range(9),range(3),range(4),range(0,8,2),range(8),range(9)):
        # s=8 represents absence or small parity of 352.
        image=transport(q,u,v)
        Q,i,e=image[q]%4,image[u],image[v]%8
        if Q==3 and e==1 and s<8 and image[s]%4==3:
            assert q==3 and v%4==1 and s%4==3
            left+=1
            continue
        tag=f"{Q}{i}{8 if Q!=3 and e%2==0 else e}"
        code=check.code_for(tag)
        assert check.allowed(270,0,code,None,check.cut)
        assert check.allowed(88,2*Q,code,None,check.cut)
        assert check.allowed(112,2*i,code,None,check.cut)
        r=next(r for r in range(48) if r%16==2*e and r%6==4)
        assert check.allowed(240,r,code,None,check.cut)
        assert check.allowed(352,1 if s==8 else 2*image[s],code,None,check.cut)
        assert code[0:3]==(1,0,1)
        codes[tag]+=1
    assert set(codes)==set(check.tags) and len(codes)==len(check.tags)
    assert left==9*3*4*2*2
    print("placements",sum(codes.values()),"remaining",left,"cases",sorted(codes.items()))


@cache
def counts(z,t,j,address):
    e,tag=address
    a,b,c=previous.counts(z,t,j,tag)
    if 2*(t-int(tag[-2]))%gcd(112,32)==0:b+=1
    if e!=8 and 2*(t-e)%gcd(240,32)==0 and (3*j+z-1)%gcd(240,27)==0:a+=200
    assert (a,b,c)==check.position(z,t,j,0,(e,9,tag))
    return a,b,c


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    if z!=1:
        return
    _,_,(plus,plain)=check.prev.request(key,code,check.cut)
    cap=check.Q(200,1000-d)
    rows=[]
    for j in range(9):
        row=[]
        for q in range(u,8,2**(l-1)):
            a=counts(z,q,j,(code[-3],code[-1]))[0]
            mass=min(1,check.Q(1000-a,1000-d))
            marked=min(2*cap,mass)
            row.append((marked-cap,mass-marked))
        rows.append(sorted(row,reverse=True))
    for a in range(l,5):
        k=2**(4-a)
        selected=[row[k//2:k] for row in rows]
        for j in range(len(selected[0])):
            col=sorted((r[j] for r in selected),reverse=True)
            assert col[0]==col[2]
        for b in (0,1):
            values=[]
            for col in zip(*selected):
                terms=sorted(col,reverse=True)
                values.extend(terms[3:] if b else terms[:3])
            p,q=map(octets.mean,zip(*values))
            assert plus[b][a-1]==1-cap-p
            assert plain[b][a-1]==q


def run():
    check.install()
    octets.geometry=geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,tag:counts(z,t,j,(code[-3],tag))
    from meetDistinctV.audit import direct
    octets.direct=direct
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
            strips(key,code)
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
