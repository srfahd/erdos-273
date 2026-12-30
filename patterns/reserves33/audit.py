"""Local capacities for available low labels."""
from functools import reduce
from itertools import combinations, product
from math import gcd
from operator import or_
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sixQuarters import check


def supports():
    parts = {
        (1,1):(280,420,600),
        (2,1):(112,240,336,400,1200),
        (4,1):(672,3360),
        (8,1):(448,),
        (1,3):(180,630,2520),
        (1,9):(270,378,540,756,7560),
        (1,27):(810,1620,2268),
    }
    total = checks = 0
    for (binary,ternary),labels in parts.items():
        for m in labels:
            a,b,c,d,e = check.core.mixed[m]
            assert m == 2**a*3**b*5**c*7**d*11**e
            factor = 5**c*7**d*11**e
            if m in (240,400,600,1200): assert factor in (5,25)
            if m not in (400,600,1200): assert factor in (5,7,35)
            assert binary == 2**max(a-3,0) and ternary == 3**max(b-1,0)
            total += 1
            for tag in check.tags:
                code = check.code_for(tag)
                for r in range(gcd(m,144)):
                    assert check.allowed(m,r,code,None,check.cut)
                    checks += 1
    print("available labels",total,"address checks",checks)


def ternary():
    thirds = [sum(1 << i for i in range(k,9,3)) for k in range(3)]
    def left(mask,t):
        count = sorted(((mask&s).bit_count() for s in thirds),reverse=True)
        a = sum(count[t:])
        b = min((mask & ~reduce(or_,p,0)).bit_count() for p in combinations(thirds,t))
        assert a == b
        return a
    tests = possible = 0
    for mask in range(512):
        for t in range(4):
            rem = left(mask,t)
            for n,u in product(range(6),range(4)):
                tests += 1
                if rem <= n + u//3:
                    continue
                possible += 1
                L = 3*t+n+u//3
                assert L <= 8
                if L >= 6:
                    assert all(mask&s for s in thirds)
                if L >= 8:
                    assert mask == 511
                if not mask & thirds[0]:
                    assert L <= 5
                    if not mask & 2:
                        assert L <= 4
                if not mask & 1:
                    assert L <= 7
    print("ternary masks",tests,"surviving",possible)


def binary():
    checks = 0
    for h,f,e in product(range(4),range(3),range(2)):
        occupied = set()
        for length in [4]*h+[2]*f+[1]*e:
            if len(occupied) == 8:
                break
            residue = next(r for r in range(8//length)
                           if not occupied.intersection(range(r,8,8//length)))
            occupied.update(range(residue,8,8//length))
        assert len(occupied) == min(8,4*h+2*f+e)
        checks += 1
    print("binary inventories",checks)


def thirds():
    from thirds33 import check as t
    tests = 0
    for tag in t.tags:
        code = t.code_for(tag)
        for m in (180,630,2520):
            for r in range(gcd(m,144)):
                assert t.allowed(m,r,code,None,t.cut)
                tests += 1
    print("third projection checks",tests)
    count = 0
    for zone in (3,5):
        for r in range(zone,210,6):
            for j in range(3):
                x = r+210*j
                for B in combinations(range(4),3):
                    half, = [h for h in range(2) if h in B and h+2 in B]
                    last, = [q for q in B if q%2!=half]
                    row = next(y for y in range(x%90,180,90) if (y//2)%2==half)
                    cell = next(y for y in range(x,2520,630) if (y//2)%4==last)
                    for a in range(2520):
                        if a%210!=r or a%18!=x%18 or (a//2)%4 not in B:
                            continue
                        assert a%630==x
                        assert a%180==row or a%2520==cell
                        count += 1
    print("covered traces",count)




def columns():
    # 28 and 42 use 0 and 1. Each of the four distinguished cells
    # therefore has one of the other five columns.
    tests = admitted = 0
    for cells in product(range(2,7),repeat=4):
        for x,y in product(range(7),repeat=2):
            tests += 1
            marked = {0,1,x,y}
            if len(marked)<4 or marked.intersection(cells):
                continue
            assert len(set(cells)) <= 3
            admitted += 1
    print("column assignments",tests,"admitted",admitted)


if __name__=="__main__":
    supports()
    ternary()
    binary()
    columns()
    thirds()
    print("PASS")
