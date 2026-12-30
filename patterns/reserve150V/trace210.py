"""Trace covers for all six-present profiles. Uses only the standard library."""
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

L = 25200
W = (280, 420, 700, 1050, 4200)
PATCH = (700, 1050, 4200)
ALWAYS = {112, 336, 2800, 630, 2520, 6300, 12600, 1008}
STEPS = {112: 8, 336: 8, 2800: 40, 630: 3, 2520: 12, 6300: 30,
         12600: 60, 1008: 24, 280: 4, 420: 2, 700: 10, 1050: 5,
         4200: 20, 180: 6, 1800: 60}
N = L//210
TRACE = range(N)
INDEX = {(j % 8, j % 3, j % 5): j for j in TRACE}
ORDERS = tuple(permutations(range(4)))


def kinds():
    assert len(INDEX) == N == 120
    assert set(STEPS) == ALWAYS | set(W) | {180, 1800}
    out = {}
    for m, step in STEPS.items():
        assert L % m == 0 and all((m+1) % i for i in range(2, isqrt(m+1)+1))
        assert m//gcd(m, 210) == step
        assert all(((210*j) % m == 0) == (j % step == 0) for j in TRACE)
        kind = m
        while kind % 2 == 0:
            kind //= 2
        while kind % 3 == 0:
            kind //= 3
        out[m] = kind
    assert {m for m,v in out.items() if v == 175} == {700,1050,4200,2800,6300,12600}
    assert {m for m,v in out.items() if v == 25} == {1800}
    assert set(out.values()) == {5, 7, 25, 35, 175}
    print("moduli",len(out),"types",sorted(out.values()))


def profiles():
    for name, grp2, count in (("P", (None,), 3), ("Q", (180,1800), 2)):
        for t, w in product(grp2, combinations(W, count)):
            stock = ALWAYS | set(w)
            if t:
                stock.add(t)
            assert len(stock) == 11
            yield name, stock


def verify(stock, quarters, jobs):
    # A job (m,e,t,h) chooses the residue of x+210j at m at the
    # position with eighth e, third t and lift h on the trace.
    assert len({m for m, *_ in jobs}) == len(jobs)
    assert all(m in stock for m,*_ in jobs)
    covered = set()
    for m, e, t, h in jobs:
        s = INDEX[e,t,h]
        covered.update(j for j in TRACE if (210*(j-s)) % m == 0)
    assert all(j in covered for j in TRACE if j % 4 in quarters)
    return 1


def split(q):
    return [(112,q,0,0), (336,q+4,0,0)]


def finish(stock, q):
    lifts = [2800,6300,12600] + [m for m in (*PATCH,1800) if m in stock]
    assert len(lifts) >= 5
    return [(1008,q,2,0)] + [(m,q+4,2,i) for i,m in enumerate(lifts[:5])]


def old420():
    assert L//420 == 60
    for m,step in ((630,3),(2520,6),(1008,12),(700,5),(1050,5)):
        assert m//gcd(m,420) == step
        assert all(((420*j) % m == 0) == (j % step == 0) for j in range(60))
    for k, n in ((2,22),(1,20)):
        left=[n]
        for slots in (3,4,6):
            n = n*(slots-1)//slots
            left.append(n)
        n = n*(5-k)//5
        assert n <= 9-3-k
        print("old 420", *left, n, "single assignments", 9-3-k)


def run():
    kinds()
    counts = Counter()
    survivors = Counter()
    jobs = Counter()
    for name, stock in profiles():
        if 420 in stock:
            counts[name,"420"] += 1
            for a,b,c,_ in ORDERS:
                if a % 2 == b % 2:
                    jobs["420"] += verify(stock,(a,b,c),[(420,a,0,0)]+split(c))
        elif 280 in stock:
            counts[name,"280"] += 1
            for a,b,c,_ in ORDERS:
                task = [(280,a,0,0)] + split(b) + [(630,c,0,0),(2520,c,1,0)]
                task += [(180,c,2,0)] if 180 in stock else finish(stock,c)
                jobs["280"] += verify(stock,(a,b,c),task)
        elif 180 in stock:
            counts[name,"180"] += 1
            for a,b,c,_ in ORDERS:
                if b % 2 == c % 2:
                    task = split(a) + [(630,b,0,0),(180,b,1,0),(2520,b,2,0)]
                    jobs["180"] += verify(stock,(a,b,c),task+finish(stock,c))
        else:
            survivors[name] += 1
            for a,b in permutations(range(4),2):
                task = split(a) + [(630,b,0,0),(2520,b,1,0)] + finish(stock,b)
                jobs["pair"] += verify(stock,(a,b),task)
            # Withdraw 420. Three jobs address the trace, leaving nine
            # arbitrary labels for the old private residues.
            for a,b,c,_ in ORDERS:
                if a % 2 == b % 2:
                    task = [(420,a,0,0)]+split(c)
                    assert len(stock | {420}) == 12 and len(task)==3
                    jobs["withdraw"] += verify(stock | {420},(a,b,c),task)
    for name in "PQ":
        print(name,"excluded by 420, 280, 180",*(counts[name,d] for d in ("420","280","180")),
              "remaining",survivors[name])
    assert survivors == {"P":1,"Q":3}
    assert jobs == {"420":112,"280":216,"180":24,"pair":48,"withdraw":32}
    print("verified covers",sum(jobs.values()),sorted(jobs.items()))
    old420()
    print("PASS")


if __name__=="__main__":
    run()
