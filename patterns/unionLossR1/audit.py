"""Check the row losses and the coefficients after removing up to four rows."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json

import check

if not __debug__:
    raise RuntimeError("Enable assertions")
check.install()


def geometry():
    cases = Counter()
    regions = (0, 1, 3, 5)
    for a, b, c, u, v, p in product(*(regions,) * 5, (0, 3)):
        if b in (0, 1):
            cut = str(b) + (str(c) if c < 2 else "S")
        elif a == b and c < 2:
            cut = f"{a}{b}{c}"
            if c:
                cut += "B" if u != 8-a else "O" if v != u else "T" if p else "D"
        else:
            continue
        cases[cut] += 1
        assert check.loss(cut) == tuple(3*(z == b) + (z == c) for z in range(2))
        labels = check.core.domain(cut)[0][1]
        code = check.code_for("111E", cut)
        for m, z in zip((108, 162, 486, 96, 192, 256), (a, b, c, u, v, p)):
            if m not in labels:
                continue
            for r in range(gcd(m,144)):
                compatible = r % 2 == bool(z) if m == 256 else 3*(r % 2) + r % 3 == z
                if compatible:
                    assert check.core.allowed(m, r, code, None, cut)
    assert sum(cases.values()) == 1152 and sorted(cases) == check.lost
    print("placements", sum(cases.values()), sorted(cases.items()))


def entries(z, q, j, caps, params):
    s, h, p, branch = params
    sites = {10:(0,0), 22:(0,0), 28:(0,0), 30:(0,0), 40:(2*s,0), 42:(0,1),
             60:(2*h,1), 66:(0,1), 100:(2*p,0), 150:(0,0)}
    if branch >= 2:
        sites[250] = (0,0)
    if branch >= 3:
        sites[126] = (0,1)
    if branch >= 4:
        sites[198] = (0,1 if branch == 4 else 4)
    active = {m for m,(x,y) in sites.items() if not (2*q-x) % gcd(m,16)
              and not (z+3*j-y) % gcd(m,27)}
    a = sum(1000 // gcd(m,125) for m in active if m % 5 == 0)
    b = sum(m % 7 == 0 for m in active)
    c = sum(m % 11 == 0 for m in active)
    D, E, F = (1000-t for t in caps)
    U = min(D,max(200,1000-a))
    V = min(7*E,1000*(7-b))
    V1 = min(7*E,1000*(6-b))
    W = min(11*F,1000*(11-c))
    T = min(U,400)
    J = (U-T)*(V-V1)
    assert 0 <= J <= (U-200)*(V-1000)
    target = (1-Q(U,D), 1-Q(V,7*E), 1-Q(W,11*F), Q(J,D*7*E), Q())
    assert check.prev.physical(z,q,j,caps,params) == target
    weights = {"H":Q(D-U,D), "pure":Q((U*V-J)*W,D*7*E*11*F),
               "plus":Q(D-T,D), "plain":Q(U-T,D)}
    for i,k,l in product(range(2),repeat=3):
        x,r = (1,1) if i or D==200 else (U-200,D-200)
        y,t = (1,1) if k or 7*E==1000 else (V-1000,7*E-1000)
        w,v = (1,1) if l or 11*F==1000 else (W-1000,11*F-1000)
        correction = J if i==k==0 else 0
        weights[i,k,l] = Q((x*y-correction)*w,r*t*v)
    return weights


@cache
def verify(z, level, r, caps, code):
    d = code[5+z]
    params = code[7:]
    cols = list(range(r,8,2**(level-1)))
    # There are three possible types of rows, each with multiplicity 27.
    rows = [[entries(z,q,j,caps,params) for q in cols] for j in range(3)]
    H, W, pure = check.factors(z,level,r,caps,code)
    if z == 1:
        plus, plain = check.prev.bands(level,r,caps,params)
    for a, (lo, hi) in enumerate(((4,8),(2,4),(1,2),(0,1)),1):
        for name in ("H","plus","plain"):
            ordered = [sorted((x[name] for x in row), reverse=name=="plain") for row in rows]
            assert ordered[0] == ordered[1] == ordered[2]
            amount = sum(ordered[0][lo:hi], Q()) / (hi-lo)
            if name == "H" or z == 1:
                result = H if name == "H" else plus if name == "plus" else plain
                assert result[0][a-1] == result[1][a-1] == amount
        n = min(len(cols),hi)
        vals = sorted([sum(sorted((x["pure"] for x in row),reverse=True)[:n])/n
                       for row in rows]*27,reverse=True)
        assert pure[a,False] == vals[0]
        assert pure[a,True] == sum(vals[:81-d])/(81-d)
        if a < level:
            continue
        for bits in product(range(2),repeat=3):
            vals = sorted([sum(sorted((x[bits] for x in row),reverse=True)[lo:hi])/(hi-lo)
                           for row in rows]*27,reverse=True)
            assert W[bits,a,False] == sum(vals[:27])/27
            assert W[bits,a,True] == sum(vals[27:81-d])/(54-d)


geometry()
records = Counter()
files = set()
expected = []
for t,c in product(check.prev.names,check.lost):
    code = check.code_for(t,c)
    ref = check.source(t,c)
    files.add(ref)
    tests = 0
    for key,v in json.load(gzip.open(ref)):
        records[key[0]] += 1
        if key[0] != "p":
            continue
        tests += 1
        _, z, level, r, d, e, f, order = key
        if z < 2:
            verify(z,level,r,(d,e,f),code)
            shape = check.core.geometry(z,level,r,c)[0]
            assert shape == ((256 >> level,)*(81-code[5+z]),5)
    expected.append([t,c,*map(str,code[5:7]),ref.stem,str(tests)])
print("files",len(files),"local",sum(p.parent==check.here for p in files))
print("records",sorted(records.items()))
print("coefficients",verify.cache_info().misses)
for mode in ("fast","signed"):
    header, *lines = (check.here/(mode+".txt")).read_text().splitlines()
    assert header == "case cut lost0 lost1 weights tests margin"
    rows = [s.split() for s in lines]
    assert [row[:-1] for row in rows] == expected
    minimum = min(int(row[-1]) for row in rows)
    assert minimum > 0
    print(mode, "cases", len(rows), "minimum", minimum)
print("PASS")
