"""Check weighted exclusions without optimizing over unseen high-prime assignments."""

import gzip
import json
import sys
import math
from pathlib import Path
from functools import lru_cache

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "priorities"))
from barrier import Check, Pair, F, S, T, K, E, g, mass, rows
import low

head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5}
U = [x for x in range(144) if all(x % m != r for m, r in head.items())]
X = Check(U, g)
Z = (0, 1, 2, 5)
assert X.ms == [21, 21, 21, 0, 0, 8]
assert X.tags[0] == X.tags[1] == X.tags[2]
rem = low.remainders()
pairs = {}


@lru_cache(maxsize=256)
def price(z, i, j, k, p, t, order):
    assert z in Z and p in (5, 7, 11) and t in (0, 1)
    assert 0 <= 5 * i <= 4000 and 0 <= 7 * j <= 6000 and 0 <= 11 * k <= 10000
    if p not in pairs:
        pairs[p] = Pair(X.U, g, p)
    pair = pairs[p]
    assert len(order) == len(pair.labels) and set(order) == set(pair.labels)
    a = pair.prices(z, {5: i, 7: j, 11: k}, t, list(order))
    a.update({m: r[z] for m, r in X.V.items()})
    assert set(a) == X.labels
    return a, rows.tailweights(X.f[z], i, j, k)


def verify(cert, fixed, output=False, even_specific=()):
    # All demand and price terms below have a common scale S.
    weights = [[F(0)] * 96 for _ in range(6)]
    add = [F(0)] * 96
    common = [[F(0)] * 96 for _ in range(2)]
    fees = {m: [0] * 6 for m in X.labels}
    rates = {b: [F(0)] * 6 for b in low.RAD}
    demand = norm = 0
    for (tag, *args), v in cert:
        assert type(v) == int
        if tag == "p":
            z, i, j, k, p, t, o = args
            assert v >= 0 and all(type(h) == int for h in (z, i, j, k, p, t, *o))
            a, w = price(z, i, j, k, p, t, tuple(o))
            demand += v * F(X.ms[z] * S, X.mod)
            norm += v
            for m, amount in a.items():
                fees[m][z] += v * amount
            for h, y in enumerate(w):
                weights[z][h] += v * y
            for b in rates:
                rates[b][z] += v * math.prod(
                    F(1000, 1000 - h)
                    for q, h in zip((5, 7, 11), (i, j, k))
                    if b % q == 0
                )
        elif tag == "H":
            z, j = args
            assert v >= 0 and z in (0, 1, 2, 3, 5) and 0 <= j < len(X.forms)
            for i, sign in X.forms[j]:
                weights[z][i] += v * sign / mass[i]
        else:
            raise ValueError(tag)
    assert norm > 0
    for i, (_, b, *_) in enumerate(T):
        i0 = i - 8 * b
        rho = max(F(0), *(w[i] for w in weights)) if b else F(0)
        add[i] += rho
        for s in (0, 1):
            common[s][i0] += (
                mass[i]
                / mass[i0]
                * (sum(weights[z][i] for z in range(3 * s, 3 * s + 3)) - rho)
            )
    for i, (_, b, *_) in enumerate(T):
        if not b:
            add[i] += max(F(0), common[0][i], common[1][i])
    tail = S * sum(
        rem[1, b] * max(y) + rem[0, b] * max(sum(y[:3]), sum(y[3:]))
        for b, y in rates.items()
    )
    listed = 0
    for m, y in fees.items():
        scores = {z: y[z] for z in Z} if m % 3 == 0 else {0: sum(y[:3]), 3: sum(y[3:])}
        if m in even_specific:
            assert m % 3 == 0
            scores = {z: scores[z] for z in range(3)}
        scores[6] = 0
        listed += scores[fixed[m]] if m in fixed else max(scores.values())
    if output:
        return demand - listed - tail, add, norm
    high = sum(r * u for r, u in zip(add, K)) + E * max(add)
    margin = (demand - listed - tail - high) / (S * norm)
    return margin


def read_cert(name):
    with gzip.open(here / (name + ".json.gz"), "rt") as f:
        return json.load(f)


def run():
    for m, z in ((28, 3), (30, 5), (36, 6), (40, 3), (42, 5), (60, 5), (72, 6)):
        name = f"{m}z{z}"
        v = verify(read_cert(name), {10: 0, m: z})
        print(name, v * 10**15 // 1, flush=True)
        assert v > 0
    # Essential 36 and 72. Neither class may be covered by the fixed head
    # or by the head together with the other class.
    from itertools import product

    free = {m: [{x for x in U if x % m == a} for a in range(m)] for m in (36, 72)}
    counts = {}
    for x, y in product(free[36], free[72]):
        if not (x - y and y - x):
            continue
        key = (min(x) % 2, min(y) % 2)
        counts[key] = counts.get(key, 0) + 1
    assert counts == {(0, 0): 612, (1, 0): 72, (0, 1): 72, (1, 1): 4}
    print("Pairs by parity", sorted(counts.items()), "total", sum(counts.values()))
    print("PASS")


if __name__ == "__main__":
    run()
