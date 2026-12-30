"""Verify strip assignments on traces with period dividing 25200."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import gcd
from audit import S, groups, capacity

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def strips(n,d):
    assert n%d==0
    return tuple(sum(1<<j for j in range(i,n,d)) for i in range(d))


@cache
def fill(n,holes,steps):
    if not holes:return ()
    if holes.bit_count()>sum(n//d for d in steps):return None
    d,*more=steps
    # Every remaining strip lies on one of the five lifts.
    if d%5==0:
        if len(steps)<sum(bool(holes&m) for m in strips(n,5)):return None
    choices={}
    for j,m in enumerate(strips(n,d)):
        todo=holes&~m
        if todo!=holes:choices[todo]=j
    for todo in sorted(choices,key=int.bit_count):
        rest=fill(n,todo,tuple(more))
        if rest is not None:return (choices[todo],)+rest
    return None


def cover(stock,period):
    n=25200//period
    pairs=sorted(((m//gcd(m,period),m) for m in stock),key=lambda p:(p[0]%5==0,p))
    sol=fill(n,(1<<n)-1,tuple(d for d,m in pairs))
    if sol is None:return None
    jobs=tuple((m,j) for (_,m),j in zip(pairs,sol))
    assert len({m for m,j in jobs})==len(jobs)
    assert all(any(period*(i-j)%m==0 for m,j in jobs) for i in range(n))
    return jobs


def stocks(present):
    for missing in combinations(sorted(S-{180}),17-present):
        p=tuple(len(set(g).intersection(missing)) for g in groups)
        if capacity(p)<6:yield missing,p


if __name__=="__main__":
    for k in (6,7):
        counts=Counter()
        for missing,p in stocks(k):
            half=cover(missing,420)
            quart=cover(missing,840)
            counts[capacity(p),half is not None,quart is not None]+=1
        print(k,counts)
        assert sum(counts.values())=={6:20,7:692}[k]
    print("PASS")
