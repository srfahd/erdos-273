"""Transport all four binary addresses and reconstruct the credited fibres."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from finishDistinctV import audit as first
from meetDistinctV import audit as second
from octQ0 import audit as octets


def cases():
    codes=Counter()
    for q,a,j,x in product((0,2),range(0,8,2),range(0,8,2),range(-1,32)):
        # x is the transformed residue of 352 modulo 32, or -1 if absent.
        image=[y if y%2 else y^q for y in range(16)]
        def flip(mod,u):
            image[:]=[y^mod if y%mod==u else y for y in image]
        if image[a]>=4:flip(4,image[a]%4)
        i=image[a]
        assert image[q]%4==0 and i in (0,2)
        if i==0 and image[j]==6:flip(4,2)
        s=None if x<0 or x%2 else image[x//2]
        if s is None or s%4:
            tag=f"{i}X9"
        elif not i and image[j]!=2:
            tag=f"0A{image[j]%8}"
        else:
            if i==2 and s%8==4:flip(4,0)
            s=image[x//2]
            if s>=8:flip(8,s%8)
            tag=f"{i}{image[x//2]}{image[j]%8}"
        assert image[a]%8==i and image[q]%4==0
        assert all(image[u]==u for u in range(1,16,2))
        assert all(image[u]%k==image[u%k]%k for u,k in product(range(16),(1,2,4,8,16)))
        assert sorted(image)==list(range(16))
        code=check.code_for(tag)
        assert any(check.allowed(336,y,code,None,"555T") for y in range(2*(image[j]%8),48,16))
        dest=x if x%2 else 2*image[x//2]
        assert check.allowed(352,dest%16,code,None,"555T")
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),sorted(codes.items()))


def directions(tag,code):
    n=previous.directions(code)
    for m in set(check.core.mixed)|set(check.core.domain("555T")[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,"555T")}
        if m==352 and tag[1]=="X":assert actual==set(range(16))-{0,8}
        elif m==352 and tag[1]!="A":assert actual=={2*int(tag[1])}
        elif m==336 and tag[2]!="9":
            assert actual=={x for x in range(4,48,6) if x//2%8==int(tag[2])}
        else:assert actual=={r for r in range(g) if check.t.prev.allowed(m,r,code,None,"555T")}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c=previous.counts(z,t,j,code[-1])
    if z and tag[2]!="9":b+=int(t%8==int(tag[2]))
    if tag[1].isdigit():c+=int(t==int(tag[1]))
    debit=200*int(not z and 3*j%27==0 and 2*t%8==2)
    entry=a-debit,b,c,debit,5*(t%2==0)
    assert entry==check.position(z,t,j,0,code[14:])
    return entry


def direct(z,caps,entry):
    if not z:return first.direct(z,caps,entry)
    return second.direct(z,caps,entry[:3])


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t.t
    octets.direct=direct
    cases()
    full=locations=0
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        locations+=directions(tag,code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            omit,data=check.request(key,code,"555T")
            if not z:
                assert {t%2 for t in range(u,16,2**(l-1))}=={int(omit)}
                if omit:assert order[-1]==70
            else:
                assert not omit
                previous.previous.strips(key,code)
        expected.append((tag,len(keys)))
    print("projections",locations,"physical cells with multiplicity",full)
    print("tests",sum(n for _,n in expected))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
