"""Reconstruct the physical and projected positions and the two normalizations."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from narrow240W import audit as previous
from meetDistinctV.reviewMeet import test
from octQ0 import audit as octets


@cache
def transport(i,e,x,k):
    odd=(x//2)^3
    even=4 if k^i==6 else 0
    def move(n):
        if n%4==1:return n
        if n%4==3:return n^odd
        t=n^i
        return t^even if t%4==2 else t
    row=[move(r) for r in range(16)]
    assert set(row)==set(range(16))
    assert all(((a-b)%n==0)==((row[a]-row[b])%n==0)
               for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
    assert move(i)==0 and move(1)==1 and move(3)%4==3
    assert move(x//2)==3 and move(e)%8 in (3,7) and move(k) in (0,2,4)
    return move(e)%8,move(k)


def cases():
    codes=Counter()
    for i,e,x,k in product(range(0,8,2),(3,7),range(6,32,8),range(0,8,2)):
        r,v=transport(i,e,x,k)
        for t,y,h in product(range(3),range(3),range(2)):
            order=list(dict.fromkeys((t,y,0,1,2)))
            image=[order.index(j%3)+3*(j//3) for j in range(81)]
            assert set(image)==set(range(81))
            assert image[t]==0 and image[y]==int(y!=t)
            assert all(((a-y)%n==0)==((image[a]-image[y])%n==0)
                       for a,n in product(range(81),(1,3,9,27,81)))
            suffix="99" if not v else str(image[y])+"9" if r==3 else "90" if not h else str(image[y])+"1"
            tag=f"J3{r}{v}"+suffix
            code=check.code_for(tag)
            assert check.allowed(352,6,code,None,check.cut)
            for n,p,z in ((336,v,4),(240,r,0),(112,0,0),(88,3,4),(396,h,4)):
                w=next(w for w in range(48) if w%16==2*p and w%6==z)
                assert check.allowed(n,w,code,None,check.cut)
            codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements tested",sum(codes.values()))
    print("tests by tag",sorted(codes.items()))


def directions(code):
    total=previous.directions(code)
    y,h=code[-4]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==396 and h!=9:assert actual=={r for r in range(g) if r%6==4 and r%4==2*h}
        else:assert actual=={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
    return total


@cache
def counts(z,t,j,params):
    (y,h)=params[0]
    a,b,c,s,width=previous.counts(z,t,j,params[1:])
    if y!=9 and (3*j+z-1-3*y)%gcd(198,27)==0:c+=1
    row=a,b,c,s,width
    assert check.position(z,t,j,0,params)==row
    return row


if __name__=="__main__":
    check.install()
    octets.geometry=previous.previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=previous.direct
    cases()
    expected=[]
    profiles=set()
    addresses=cells=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        addresses+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            previous.previous.previous.strips(key,code)
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    profiles.add(((d,e,f),*counts(z,t,j,code[14:])[:3]))
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in sorted(profiles)))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        assert all(int(b)+int(c)==int(r)>0 and int(c)>0 for t,n,b,c,r in rows)
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
    print("PASS")
