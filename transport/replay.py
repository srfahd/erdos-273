"""Recheck the core search in Python using the stage tables from check.py."""
from fractions import Fraction as F
from math import gcd
from functools import lru_cache

from core import D, Q, classes, excess
from split.check import discount
from transport.check import H, UNIT, TARGET, grid_shell, tables


def sorting():
    for p,r,b in [(2,2,16), (2,4,16), (2,8,16), (3,3,9), (5,1,5), (7,1,7)]:
        h = next(x for x in range(0,Q,Q//b) if x%b == r)
        for k in range(1,p):
            for j in range(k,0,-1):
                yield sum(1<<x for x in range(Q) if x//r%p==j), h


def summary(tags):
    # For one-shell labels with the same d the maximizing address has
    # identical prices. Combine these labels before packing the columns.
    sparse = {}
    dense = []
    for d, rates in tags:
        if len(rates) == 1:
            (g, w), = rates.items()
            sparse[d,g] = sparse.get((d,g),0) + w
        else:
            dense.append((d,rates))
    dense.extend((d,{g:w}) for (d,g),w in sorted(sparse.items()))
    return dense


def check_tables(raw, credit, tags, weights):
    steps = list(sorting())
    shells = {g:sum(1<<x for x in range(Q) if grid_shell(x)==g) for g in range(1,841) if 840%g==0}
    dense = summary(tags)
    # No carry between 64-bit columns, even summing all six rows.
    assert sum(w*shells[g].bit_count() for _,v in dense for g,w in v.items()) < 2**63
    modulus = 2**64 - 1
    marker = sum(1<<(64*i+63) for i in range(len(dense)))
    parity = sum(modulus<<(64*i) for i,(d,_) in enumerate(dense) if d==2)
    factors = []
    for g,m in shells.items():
        w=sum(v.get(g,0)<<(64*i) for i,(_,v) in enumerate(dense))
        factors.extend((j,m & mask,w) for j,mask in enumerate(classes(Q,6)))

    def larger(a,b):
        high = ((a|marker)-b) & marker
        take = high-(high>>63)
        return (a&take) | (b&~take)

    @lru_cache(maxsize=5000)
    def pay(U):
        for mask, h in steps:
            swaps = mask & ~U & ((U<<h)|(U>>(Q-h)))
            U ^= swaps | ((swaps>>h)|(swaps<<(Q-h))) & ((1<<Q)-1)
        V = [0]*6
        for row, m, w in factors:
            V[row] += w*(m & ~U).bit_count()
        pair = larger(sum(V[::2]),sum(V[1::2]))
        best = V[0]
        for x in V[1:]:
            best=larger(best,x)
        return (((pair&parity)|(best&~parity)) % modulus) * (D//H)

    def forest(U):
        nonlocal leaves
        leaves+=1
        return discount(U)

    assert D%H == 0
    leaves=0
    rates={g:F(v*sum(gcd(j,Q)==g for j in range(Q)),H) for g,(_,v) in weights.items()}
    needed=TARGET-F(credit*H//UNIT,H)
    got=excess(rates,needed,penalty=pay,leaf_bonus=forest)
    print("python replay",pay.cache_info(),"forests",leaves,flush=True)
    if got!=needed or raw-TARGET>=1:
        raise ArithmeticError(got)
    print("PASS")


if __name__ == "__main__":
    import sys
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_tables(*tables(sys.stdin.read()))
