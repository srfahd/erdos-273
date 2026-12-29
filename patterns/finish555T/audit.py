"""Audit the digit split, supports, physical widths and the prices involving 330."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import permutations, product
from math import gcd, lcm
import gzip
import json

import check
from kernel import A, J, S, area, depth, mixed
from row270.sieve import histogram

if not __debug__:
    raise RuntimeError("Enable assertions")
check.install()


@cache
def physical(tag, z, q, j, caps):
    # Representatives of original binary and ternary projections after normalization.
    reps = {10:0, 22:0, 28:0, 30:0, 40:2, 42:4, 60:10, 66:4,
            70:0, 100:2, 112:0, 126:10, 150:0, 210:4, 250:0, 270:0, 420:0}
    if tag.startswith("X"):
        reps[88] = 2*int(tag[-1])
    active = {m for m, r in reps.items() if (2*q-r) % gcd(m,16) == 0
              and (z+3*j-r) % gcd(m,27) == 0}
    targets = active & {70, 210, 420}
    single = active - targets
    a, b, c = [sum((Q(1,gcd(m,p**3)) for m in single if m%p == 0), Q())
               for p in (5,7,11)]
    d, e, f = (Q(v,1000) for v in caps)
    v = Q(1,5)/(1-d)
    M = max(v, min(1,(1-a)/(1-d)))
    assert b + Q(len(targets),7) <= Q(6,7)
    # The five normalized digits are 10, 30=60, 40, G, 100 in that order.
    slots = set(range(25))
    for m, t in ((10,0),(30,1),(60,1),(40,2)):
        if m in active:
            slots -= set(range(t,25,5))
    if 100 in active and 40 not in active:
        slots.remove(4)
    other = min(M, len({s for s in slots if s % 5 != 3}) * v/5)
    assert other >= v
    W = min(1,(1-b)/(1-e))
    inside = min(1,(1-b-Q(len(targets),7))/(1-e))
    J0 = M*W - (other*W + (M-other)*inside)
    assert check.physical(z,q,j,caps,tag) == (
        1-M, 1-W, max(0,(c-f)/(1-f)), J0, Q()
    )
    return targets


def addresses(code):
    tag = code[7]
    fixed = {10:(2,0), 22:(2,0), 28:(4,0), 30:(6,0), 40:(8,2), 42:(6,4),
             60:(12,10), 66:(6,4), 70:(2,0), 88:(2,0), 100:(4,2), 112:(16,0),
             126:(6,4), 150:(6,0), 198:(6,4), 210:(6,4), 250:(2,0),
             270:(6,0), 330:(6,4), 396:(6,4), 420:(12,0)}
    if tag.startswith("X"):
        fixed[88] = (8,2*int(tag[-1]))
    count = 0
    for m in set(check.core.mixed) | set(check.core.domain("555T")[0][1]):
        d, y = fixed.get(m,(1,0))
        g = gcd(144,m)
        assert not g % d
        for r in range(g):
            assert check.allowed(m,r,code,None,"555T") == (r % d == y)
            count += 1
    return count


def integrate(req):
    # Independent prefix arithmetic for the 330 group and shortened 330 interval.
    # Work with unsigned rank widths, adjusting rank zero directly by its discount.
    (shape, caps, order, bands), group, omit, strip = req
    assert (330 in group) != strip and not omit
    assert not group or group == (70,210,330)
    sizes = [p**d for p,d in zip((5,7,11), depth)]
    L,V,W = [(1000-c)*t for c,t in zip(caps,sizes)]

    def marks(p,d):
        return [1000*p**(d-k) for k in range(d+1)] + [0]

    u,v,w = [marks(p,d) for p,d in zip((5,7,11),depth)]
    widths = [L-u[1]]+[u[k]-u[k+1] for k in range(1,len(u)-1)]
    unit = widths[1]
    assert 4*(u[1]-u[2]-u[2]) == 3*unit
    types = sorted({(i,j) for a,b,k,i,j in mixed.values() if i and j})
    zero = (0,)*len(types)
    grid = tuple((s,t,tuple(min(s,v[i])*min(t,w[j]) for i,j in types))
                 for s in {0,V,*v[1:]} for t in {0,W,*w[1:]})

    @cache
    def loss(x,y,N):
        if N == zero:
            return max(0,x)*W + max(0,y)*V
        if x >= 0 and y >= 0:
            return x*W + y*V + sum(t*v[i]*w[j] for t,(i,j) in zip(N,types))
        return max(x*t+y*s+sum(n*a for n,a in zip(N,coefs)) for s,t,coefs in grid)

    @cache
    def intervals(single,count,seen):
        spare = max(0,u[0]-L-single)
        # Spend reserve on the common digit first, if present. Otherwise the
        # 330 interval occupies three quarters of rank one once it is inserted.
        xs, ys = [], []
        if group:
            spend = min(unit,spare)
            xs.extend([unit-spend]*2)
            ys.append(unit-spend)
            spare -= spend
        if seen:
            assert strip and not spare
            ys.append(unit-u[2])
        for _ in range(count):
            spend = min(unit,spare)
            xs.append(unit-spend)
            spare -= spend
        ends = sorted({0,unit,*xs,*ys})
        return tuple((b-a, sum(t>a for t in xs), sum(t>a for t in ys))
                     for a,b in zip(ends,ends[1:]))

    costs = Counter()
    mult = lcm(*(t.denominator for line in bands for t in line))
    for (a,b), (mass,_) in histogram(shape,A,J).items():
        if not mass:
            continue
        discount = bands[int(b==1)][min(a,4)-1]
        top = (L-u[1])*mult - L*int(discount*mult)
        assert top >= 0
        ranks = range(len(widths))
        x = [V-v[0]+2*v[1]*int(bool(group) and k>=2) for k in ranks]
        y = [W-w[0]+w[1]*int(bool(group) and k>=2) for k in ranks]
        N = [zero]*len(widths)
        seen = False
        single = count = last = 0
        for m in (None,*order):
            if m in group:
                continue
            if m is not None:
                a0,b0,k,i,j = mixed[m]
                if a0>a or b0>b:
                    continue
                if not i+j:
                    single += u[k]
                else:
                    for h in range(k,len(widths)):
                        if h==1 and k==i==1 and j==0:
                            count += 1
                        elif h==1 and m==330:
                            assert strip and (k,i,j)==(1,0,1)
                            seen = True
                        elif i*j:
                            N[h] = tuple(n+int(t==(i,j)) for t,n in zip(types,N[h]))
                        elif i:
                            x[h] += v[i]
                        else:
                            y[h] += w[j]
            value = max(0,single+L-u[0])*V*W
            value += sum(widths[h]*loss(x[h],y[h],N[h]) for h in ranks if h>=2)
            value += sum(width*loss(x[1]+nx*v[1],y[1]+ny*w[1],N[1])
                         for width,nx,ny in intervals(single,count,seen))
            value = mult*value + top*loss(x[0],y[0],N[0])
            assert value >= last
            costs[70 if m is None else m] += mass*(value-last)
            last = value
        assert seen == strip
    scale = area*L*V*W*mult
    result = {m:(S*costs[m]+scale-1)//scale for m in mixed}
    prices = check.prices(req)
    # Shortened prices separately round the two endpoint calculations upward.
    assert all(0 <= prices[m]-result[m] <= int(strip) for m in mixed)
    return sum(prices[m] != result[m] for m in mixed)


def run():
    # The five distinct digits of 10, 30=60, 40, 70=210=420, and 100.
    # The digit of 330 differs from 10 by its private point.
    choices = Counter()
    for excluded,a,b,g,x in permutations(range(5)):
        for t in (a,b,g,x):
            for h,e in product(range(0,8,2), range(4)):
                # Put 112 on eighth 0 and preserve the quarter of 40.
                q = e if e % 2 else e ^ (h % 4)
                choices[{a:"A", b:"B", g:"G", x:"X"+str(q)}[t]] += 1
    assert set(choices) == set(check.names)
    print("normalized", sorted(choices.items()), flush=True)
    records = Counter()
    projections = cells = compared = rounded = 0
    expected = []
    for tag in check.names:
        code = (*check.prod.base[:7],tag)
        projections += addresses(code)
        tests = grouped = joint = removed = shortened = 0
        for key, weight in json.load(gzip.open(check.here/(tag+".gz"))):
            records[key[0]] += 1
            if key[0] != "p":
                continue
            tests += 1
            _,z,level,r,d,e,f,order = key
            qs = range(r,8,2**(level-1))
            req = check.request(key,code,"555T")
            original, group, omit, strip = req
            if z >= 3:
                assert not (group or omit or strip)
                continue
            common = {70,210,420}
            for q,j in product(qs,range(9)):
                common &= physical(tag,z,q,j,(d,e,f))
                cells += 1
            # Every grouped target must be present in the full test, and
            # contribute at the specified low rank in every compressed cell.
            if group:
                grouped += 1
                joint += 330 in group
                assert group[0]==70 and set(group)-{330} == common
                assert 330 not in group or (tag=="G" and z==1)
                assert sum(Q(1000,11*(1000-f)) if m==330 else Q(1000,7*(1000-e))
                           for m in group) <= 1
                for (a,b), (mass,_) in histogram(original[0],A,J).items():
                    if mass:
                        assert all(mixed[m][0]<=a and mixed[m][1]<=b for m in group)
            killed = ((tag=="A" and all(q%2==1 for q in qs))
                      or (tag=="B" and all(q%4==1 for q in qs)))
            assert omit == (z==1 and killed)
            if omit:
                assert not strip and 330 not in group
                removed += 1
            if strip:
                shortened += 1
                assert not group and tag.startswith("X") and z==1
                assert all(q%2==1 for q in qs)
                prefix = (10,250,100,60) + ((40,) if all(q%4==1 for q in qs) else ())
                assert tuple(order[:len(prefix)]) == prefix
                assert d <= sum(1000//gcd(m,125) for m in prefix)
                for q in qs:
                    for m,t in ((10,0),(250,0),(100,2),(60,2),(40,2)):
                        if m in prefix:
                            assert (2*q-t) % gcd(m,16) == 0
                # A child of the digit at 330 is deleted by 100. The
                # remaining interval has four children, one at rank >=2.
                assert all(sum(i!=k for i in range(5))-1 == 3 for k in range(5))
            if 330 in group or strip:
                rounded += integrate(req)
                compared += len(mixed)
        expected.append((tag,tests,grouped,joint,removed,shortened))
        print(*expected[-1], flush=True)
    print("records", sorted(records.items()))
    print("projections", projections, "cells", cells)
    print("independent prices", compared, "higher by one", rounded)
    for mode in ("fast","signed"):
        header, *rows = (check.here/(mode+".txt")).read_text().splitlines()
        assert header == "case tests grouped with330 deleted shortened margin"
        parsed = [row.split() for row in rows]
        assert [(row[0],*map(int,row[1:-1])) for row in parsed] == expected
        floor = min(int(row[-1]) for row in parsed)
        assert floor > 0
        print(mode, "minimum", floor)
    print("PASS")


if __name__ == "__main__":
    run()
