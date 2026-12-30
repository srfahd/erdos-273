"""A finite model for the ten-class exposure and the second witness tests.
This does not construct an integer covering system.
"""
from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import gcd,isqrt,lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

MOVING=(42,210,66,126,198,330,462,396,336,378)
L=lcm(*MOVING)
assert L==166320
FREE=tuple(m for m in MOVING if m not in (42,210,126))

# e, v, f, g, h stand for residues 1+2e mod 16, 3+3v mod 27,
# f mod 5, g mod 7 and h mod 11. They specify one residue mod L.
POINTS=(
 (0,0,1,0,2),(1,3,2,0,1),(2,1,3,0,0),(3,4,4,0,2),
 (0,0,2,1,0),(1,3,2,1,0),(2,1,2,1,1),(3,4,2,1,2),
 (4,2,4,4,0),(6,5,3,4,1),
 (4,6,1,3,3),(6,7,3,3,4),(4,6,1,5,5),(6,7,3,5,6),
 (4,6,1,6,7),(6,7,3,6,8),(4,6,1,1,9),
)


def crt(pairs):
    n=lcm(*(q for q,a in pairs))
    v=sum(a*(n//q)*pow(n//q,-1,q) for q,a in pairs)%n
    assert all(v%q==a%q for q,a in pairs)
    return v


def point(row):
    e,v,f,g,h=row
    return crt(((16,1+2*e),(27,3+3*v),(5,f),(7,g),(11,h)))


F=tuple(map(point,POINTS))
assert len(set(F))==17 and {x%6 for x in F}=={3}

# Fixed R1 traces.  The 60 digit giving the common row of 70 and 210 is 2.
FIXED={
    10:((2,1),(5,0)),22:((2,1),(11,10)),28:((4,1),(7,2)),
    40:((8,3),(5,1)),70:((2,1),(5,2),(7,3)),88:((8,7),(11,0)),
    100:((4,3),(25,4)),112:((16,13),(7,1)),250:((2,1),(125,24)),
    280:((8,5),(5,1),(7,4)),
    672:((32,21),(3,0),(7,5)),
    1008:((16,9),(9,3),(7,4)),
    2016:((32,17),(9,0),(7,6)),
}
assert all(lcm(*(q for q,a in pairs))==m for m,pairs in FIXED.items())
base={m:crt(spec) for m,spec in FIXED.items()}
M=lcm(L,*FIXED)
assert M==50*L
for m in (*MOVING,*FIXED):
    assert all((m+1)%d for d in range(2,isqrt(m+1)+1))


def covered(x,residues):
    return {m for m,a in residues.items() if x%m==a}


def survivors():
    counts=[]
    for x in F:
        n=sum(not covered(y,base) for y in range(x,M,L))
        assert n
        counts.append(n)
    print("exposed residues",*F)
    print("surviving lifts",*counts)


def enumerate_covers():
    # One possible residue per label. The zero option collects all classes
    # hitting none of F. The recurrence counts all choices on F including
    # overlapping and redundant choices.
    def options(m):
        return [0]+[sum(1<<j for j,x in enumerate(F) if x%m==r)
                    for r in sorted({x%m for x in F})]
    choices=[options(m) for m in MOVING]
    @cache
    def solve(i,left):
        if i==len(MOVING):return (int(not left),0)
        if sum(max((left&b).bit_count() for b in row)
               for row in choices[i:])<left.bit_count():
            return 0,0
        count=blank=0
        for b in choices[i]:
            a,c=solve(i+1,left&~b)
            count+=a
            blank+=a if not b else c
        return count,blank
    total,blank=solve(0,(1<<len(F))-1)
    print("all covers",total,"with an empty choice",blank)
    assert total==5040 and not blank


def assignments():
    unique=set()
    for perm in permutations(F[10:]):
        z={42:F[0]%42,210:F[4]%210,126:F[8]%126}
        z.update((m,x%m) for m,x in zip(FREE,perm))
        assert set(z)==set(MOVING)
        assert all(v%6==3 for v in z.values())
        assert z[336]%4==base[28]%4
        assert z[210]%5==base[70]%5==2
        hits=[covered(x,z) for x in F]
        assert hits[:10]==[{42}]*4+[{210}]*4+[{126}]*2
        assert all(covered(x,z)=={m} for m,x in zip(FREE,perm))
        unique.add(tuple(z[m] for m in MOVING))
        yield z
    assert len(unique)==5040


if __name__=="__main__":
    print("L",L,"M",M)
    print("fixed",sorted(base.items()))
    survivors()
    enumerate_covers()
    print("permutations",len(list(assignments())))
    print("PASS")
