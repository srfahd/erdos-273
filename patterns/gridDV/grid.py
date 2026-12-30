"""Small-side geometry and large-side normalizations at the twelve pairs."""
from collections import Counter
from itertools import permutations, product
from math import gcd
import sys
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")

here=Path(__file__).resolve().parent
pairs={10:(6,22,30,70),22:(6,30,46,70),34:(6,22,30,46)}
small={23,39,59,71,75,95,107,111,123,143}
live=small|{x for x in range(0,144,2) if x%3!=2}
axis="quarter280-eighth336/420/462"

def free(a,b):
    blocked={4:0,6:1,12:2,16:2,18:0,36:a,72:b}
    return {x for x in range(144) if all(x%n!=r for n,r in blocked.items())}


def verify_partition(mapping):
    assert set(mapping)==set(range(144))
    for d in range(2,145,2):
        if 144%d==0:
            assert all(y%d==mapping[x%d]%d for x,y in enumerate(mapping))


def ternary_maps():
    choices=list(permutations(range(3)))
    for outer,a,b,c in product(choices,repeat=4):
        yield tuple(outer[x%3]+3*(a,b,c)[x%3][x//3] for x in range(9))


def frame():
    maps=list(ternary_maps())
    totals=0
    assert {x for x in live if x%2}==small
    table={z:sorted(x for x in live if x%3+3*(x%2)==z) for z in range(6)}
    assert list(map(len,table.values()))==[24,24,0,4,0,6]
    for z in (3,5):print("region",z,*table[z])
    for a,bs in pairs.items():
        for b in bs:
            clear=free(a,b)
            count=0
            for y in maps:
                # Translate by one then choose any tree permutation at 3
                # on odd transformed integers. Leave the binary digit fixed.
                def image(n):
                    x=(n+1)%144
                    if x%2:return (x+64*(y[x%9]-x%9))%144
                    return x
                if {image(n) for n in clear}!=live:continue
                mapping=[image(n) for n in range(144)]
                verify_partition(mapping)
                assert all((n+1-x)%16==0 for n,x in enumerate(mapping))
                origin={n%6 for n,x in enumerate(mapping) if x%2 and x%3==2}
                r=4 if b in (6,30) else 0
                assert origin=={r}
                assert {n%6 for n,x in enumerate(mapping) if x%2 and x%3==0}=={4-r}
                count+=1
            assert count>0
            totals+=count
            print("pair",a,b,"maps",count,"original region 5 residue",r)
    assert len(maps)==1296 and sum(map(len,pairs.values()))==12
    print("compatible small-side maps",totals)


def large():
    # Coordinates on the large parity. Flip successive binary digits
    # at each prefix, including all flips needed to locate 28 and 40.
    perms=[]
    for a,*bits in product(range(2),repeat=7):
        P=tuple(t^a^(2*bits[t%2])^(4*bits[2+t%4]) for t in range(8))
        assert set(P)==set(range(8))
        for t in range(8):
            assert P[t^4]==(P[t]^4) and P[t^2]%4==((P[t]%4)^2)
        expansion=[x if x%2 else (x+18*(P[(x//2)%8]-(x//2)%8))%144
                   for x in range(144)]
        verify_partition(expansion)
        assert all(expansion[x]==x for x in small) and {expansion[x] for x in live}==live
        perms.append(P)
    assert len(set(perms))==128
    reduced=Counter()
    for b28,q40,q88,e112 in product(range(2),range(4),range(4),range(8)):
        if q40%2==b28 or e112%2!=b28 or q88==q40:continue
        targets={(P[q88]%4,P[e112]) for P in perms
                 if P[b28]%2==0 and P[q40]%4==1 and P[q88]%4 in (0,3)
                 and P[e112] in ((0,2) if P[q88]%4==0 else (0,))}
        assert len(targets)==1
        reduced.update(targets)
    print("normalized quarters and eighths",sorted(reduced.items()))
    assert set(reduced)=={(0,0),(0,2),(3,0)}
    # On a large region the next two ternary digits give 9 choices.
    # A permutation must preserve the partition into three thirds.
    later=list(ternary_maps())
    for p in later:
        assert set(p)==set(range(9))
        assert all(p[j]%3==p[j%3]%3 for j in range(9))
    rel=Counter()
    for orientation in (0,1):
        # If necessary swap regions 0 and 1 only on even addresses.
        initial=(orientation,1-orientation,2)
        swap=[x if x%2 else (x+64*(initial[x%3]-x%3))%144 for x in range(144)]
        verify_partition(swap)
        assert {swap[x] for x in live}==live and all(swap[x]==x for x in small)
        for old,third,ninth in product(range(2),range(3),range(9)):
            z=initial[old]
            assert initial[orientation]==0 and initial[1-orientation]==1
            target=int(z==1 and ninth%3!=third)
            if z==1:
                assert any(p[ninth]==target and p[third]%3==0 for p in later)
            else:
                assert any(p[ninth]==0 for p in later)
                assert any(p[third]%3==0 for p in later)
            rel[z,target]+=1
    print("normalized ternary placements",sorted(rel.items()))
    assert sum(rel.values())==108


def support():
    path=here.parent/"markSmall60V"/"support.txt"
    data={}
    for line in path.read_text().splitlines()[3:-1]:
        n,d,*A=map(int,line.split())
        g=gcd(144,n)
        assert not g%d and n not in data
        R={t%g for t in live if t%d in A}
        if n==198:R={r for r in R if r%6!=3}
        assert R
        data[n]=(g,R)
    assert len(data)==39
    return data


def write_table():
    print("m divisor allowed residues")
    for n,(g,R) in sorted(support().items()):
        print(n,g,*sorted(R))


if __name__=="__main__":
    assert sys.argv[1:] in ([],["--table"])
    if sys.argv[1:]:
        write_table()
    else:
        frame()
        large()
        print("PASS")
