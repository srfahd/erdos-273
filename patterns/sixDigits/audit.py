"""Finite deductions for two missing quarters and the exchange at 420."""

from itertools import product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


Q = set(range(4))
H = [{q for q in Q if q%2 == i} for i in range(2)]
sets = [{q for q in Q if i >> q & 1} for i in range(16)]


def counts():
    pairs = missed = 0
    for A,B in product(sets,repeat=2):
        if min(len(A),len(B)) < 2 or len(A)+len(B) < 6:
            continue
        pairs += 1
        assert len(A & B) >= 2 and len(Q-A)+len(Q-B) <= 2
        for half in H:
            if not A & half:
                assert B == Q
        for mask in sets:
            if not mask & B and len(mask) >= 2:
                assert len(mask) == 2 and A == Q
                missed += 1
        if B == Q:
            for q,h in product(range(4),range(2)):
                assert q in B and H[h] <= B
                if q%2 == h:
                    assert q in H[h] & B
    print("quarter sets",pairs,"two losses",missed)


def rows():
    # Name the distinct rows of 10 and 30 by 0 and 1.
    for h in (0,1):
        possible = opposite = exchange = 0
        for f,g,x,y,a in product(range(5),repeat=5):
            # f,g,x,y,a are the digits of 40,60,100,150,70.
            if a in (0,1):
                continue
            valid = True
            for q in Q:
                active = [0,1]+[f]*(q==1)+[g]*(q%2==h)
                valid &= len(set(active)) == len(active)
                valid &= y not in active and (not q%2 or x not in active)
            if not valid:
                continue
            possible += 1
            assert y not in (0,1,f,g) and x not in (0,1,f)
            if h:
                assert len({0,1,f,g}) == 4 and x == y
            if a == f:
                continue
            opposite += 1
            if h:
                assert a in (g,y)
            if a == g:
                continue
            exchange += 1
            if h:
                assert a == x == y
        assert possible and opposite and exchange
        print(f"1{h}1", "all quarters / opposite half / avoid 60",
              possible, opposite, exchange)


def traces():
    assert gcd(210,280) == 70
    period = 840
    def trace(x,m):
        return set(range(x % m,period,m))
    transfers = blocked = visible = 0
    for r in (3,5):
        for d,h in product(range(r,210,6),(1,3)):
            # h is the odd residue modulo 4 of the class at 28.
            b = next(x for x in range(h,28,4) if x%7 == d%7)
            f = next(x for x in (d,d+210) if x%4 != h)
            for a in range(8-r,420,6):
                old = trace(d,210) | trace(a,420)
                new = trace(a,210) | trace(f,420) | trace(b,28)
                assert old <= new
                assert a%210%6 == 8-r and f%6 == r
                transfers += 1
            for e in range(d%70,280,70):
                if e%4 == h:
                    assert trace(e,280) <= trace(b,28)
                    blocked += 1
                else:
                    part = {x for x in trace(e,280) if x%6 == r}
                    assert part and part <= trace(d,210)
                    visible += 1
    print("transfers",transfers,"280 on either half",blocked,visible)


if __name__ == "__main__":
    counts()
    rows()
    traces()
    print("PASS")
