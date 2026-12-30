"""Independent finite tests for the five-label exchange.
Pass NOTE25 UPDATE --signed to check the actual mixed table as well.
"""
from collections import Counter
from itertools import product, combinations
from math import isqrt, lcm
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

aux=(672,1008,2016)
listed={112:(4,0),336:(4,1),672:(5,1),1008:(4,2),2016:(5,2)}


def admissible():
    if len(sys.argv)>1:
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
        from high336V import check
        check.core.tables(Path(sys.argv[1]))
    for m,(x,y) in listed.items():
        assert 2**x*3**y*7==m and all((m+1)%d for d in range(2,isqrt(m+1)+1))
        if len(sys.argv)>1:
            assert check.core.mixed[m]==(x,y,0,1,0)
    print("admissible type 7",*listed)


def patterns():
    pts=frozenset(range(0,2016,336))
    counts={}
    for mask in product((False,True),repeat=3):
        absent=tuple(m for flag,m in zip(mask,aux) if flag)
        possible={frozenset()}
        for m in absent:
            possible={s|frozenset(x for x in pts if x%m==y%m) for y in pts for s in possible}
        survive=[]
        for n in range(7):
            for ss in combinations(pts,n):
                s=frozenset(ss)
                if any(s<=chosen for chosen in possible):continue
                survive.append(s)
                rows=Counter(x%672 for x in s)
                cols=Counter(x%1008 for x in s)
                if 672 in absent:
                    assert len(rows)==2
                    if len(absent)>1:assert min(rows.values())>=2
                if 1008 in absent:
                    assert len(cols)>=2
                    if 2016 in absent:assert n-max(cols.values())>=2
                if 2016 in absent:assert n>=2
                if len(absent)==3:assert s==pts
        count=Counter(map(len,survive))
        counts[mask]=min(count)
        print("absent",absent,"survivors by size",sorted(count.items()))
    assert list(counts.values())==[1,2,2,3,2,4,4,6]


def traces():
    # Test every possible transferred 336 modulo 2016, including both
    # orientations and both odd choices for the half of 28.
    ex=st=collision=0
    assert lcm(112,6)==336
    for z,h in product((3,5),(1,3)):
        R0=set(range(8-z,2016,6))
        R1=set(range(z,2016,6))
        frame=set(range(1,2016,6))
        cs={i:set(range(i,2016,112)) for i in range(h,112,4)}
        ds={i:set(range(i,2016,336)) for i in range(z,336,6) if i%4==h}
        assert len(cs)==len(ds)==28
        for c,C in cs.items():
            B=C&R0
            assert B==set(range(min(B),2016,336))
            for d,D in ds.items():
                if d%112==c:continue
                assert not C&D
                U=cs[d%112]
                assert D==U&R1
                assert C<=B|(C&R1)|frame
                assert B<=R0 and len(U&R0)==len(B)==6
                ex+=1
        for m in aux:
            for a in range(m):
                F=set(range(a,2016,m))
                G=set(range(a%336,2016,336))
                assert F<=G
                old={x%(m//7) for x in F&R0}
                assert all(x%48==(a%336)%48 for x in old)
                for d,D in ds.items():
                    if a%112==d%112:
                        U=cs[d%112]
                        assert F<=U
                        assert all(x%16==(d%112)%16 for x in old)
                        st+=1
                    if F<=R1 and a%112==d%112:
                        assert F<=D
                        collision+=1
    print("initial exchanges",ex,"matching transfers",st,"collisions",collision)


if __name__=="__main__":
    admissible()
    patterns()
    traces()
    print("PASS")
