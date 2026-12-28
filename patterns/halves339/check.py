"""Rational replay of binary half tests with assignment masks."""

from collections import defaultdict
import gzip, json, math, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from case375.check import (
    Check,
    Pair,
    low,
    rows,
    F,
    S,
    T,
    mass as mu,
    K,
    E,
    rem,
    Z,
    coupon,
    G,
    B,
    pos,
    basic,
)

g = rows.enumerate_labels()
for m in (36, 72, 108):
    del g[0][0][m]
n = 432


def domain(a, b, c):
    head = {4: 1, 6: 1, 12: 3, 16: 2, 18: 5, 36: a, 72: b, 108: c}
    U = rows.Domain(
        [x for x in range(n) if all(x % m != r for m, r in head.items())], 4, 3
    )
    return [
        Check(A, g)
        for A in [U]
        + [rows.Domain([x for x in U if x // 2 % 2 == s], 4, 3) for s in (0, 1)]
    ]


X, *halves = domain(11, 2, 35)
assert X.ms == [63, 63, 60, 0, 0, 8]
pairs = {}


def test(z, s, i, j, k, p, t, order, *, data=None):
    whole, *parts = data if data is not None else (X, *halves)
    assert z in (0, 1, 2, 3, 5) and p in (5, 7, 11) and t in (0, 1)
    assert 0 <= i <= 800 and 0 <= 7 * j <= 6000 and 0 <= 11 * k <= 10000
    assert s in (0, 1, 2) and (z < 3 or s == 2)
    B = whole if s == 2 else parts[s]
    if (B, p) not in pairs:
        pairs[B, p] = Pair(B.U, B.groups, p)
    pair = pairs[B, p]
    assert all(type(a) == int for a in order) and sorted(order) == sorted(pair.labels)
    caps = (i, j, k)
    v = pair.prices(z, dict(zip((5, 7, 11), caps)), t, order)
    v.update({m: y[z] for m, y in B.V.items()})
    assert set(v) == whole.labels
    weights = rows.tailweights(B.f[z], *caps)
    rates = {
        b: math.prod(F(1000, 1000 - h) for q, h in zip((5, 7, 11), caps) if b % q == 0)
        for b in low.RAD
    }
    return F(B.ms[z], B.mod), v, weights, rates


def verify(cert, region, binary, *, data=None, forced=(30, 42, 60, 66, 96)):
    whole = X if data is None else data[0]
    masks = []
    weights = [[F(0)] * 96 for _ in range(6)]
    delta = defaultdict(F)
    rates = defaultdict(F)
    listed = defaultdict(F)
    demand = fee = F(0)
    norm = 0

    def dv(z, i, y):
        delta[z if T[i][1] else 0, i] += y

    for (tag, *args), v in cert:
        assert type(v) == int and type(tag) == str
        if tag == "W":
            h, perm = args
            assert (
                -v > 0
                and type(h) == int
                and 0 <= h < len(G)
                and all(type(z) == int for z in perm)
                and sorted(perm) == list(range(6))
            )
            masks.append((h, perm, -v))
            continue
        if tag == "p":
            assert all(type(a) == int for a in args[:-1])
        else:
            assert all(type(a) == int or a is None for a in args)
        if tag == "p":
            assert v > 0
            z, s = args[:2]
            d, price, w, r = test(*args, data=data)
            demand += v * d
            for m, u in price.items():
                listed[z, s, m] += v * u
            norm += v
            for i, y in enumerate(w):
                if s == 2:
                    weights[z][i] += v * y
                elif i < 24:
                    assert y == 0
                else:
                    if s == 0:
                        weights[z][i % 24] += v * y * mu[i] / mu[i % 24]
                    else:
                        weights[z][i] += v * y
                    dv(z, i, v * y * (1 - 2 * s))
            for b in low.RAD:
                rates[z, s, b] += v * r[b]
        elif tag == "H":
            z, j = args
            assert v >= 0 and z in Z and 0 <= j < len(whole.forms)
            for i, sign in whole.forms[j]:
                weights[z][i] += v * sign / mu[i]
        elif tag in ("d0", "d1"):
            z, i, j = args
            assert v >= 0 if tag == "d0" else v <= 0
            assert z in (0, 1, 2) and 24 <= j < 96
            if i is not None:
                assert 24 <= i < 96 and all(a <= b for a, b in zip(T[i], T[j]))
            for a, sign in ((i, -1), (j, 1)):
                if a is None:
                    continue
                dv(z, a, v * sign * mu[j] / mu[a])
                if tag == "d1":
                    weights[z][a] -= v * sign * mu[j] / mu[a]
                    weights[z][a % 24] += v * sign * mu[j] / mu[a % 24]
        else:
            raise ValueError("Unknown record")
    assert norm > 0
    # Residual coefficients on D_0 are bounded by 0 <= D_0 <= X.
    for (z, i), v in delta.items():
        weights[z][i] += max(F(0), v)

    def charge(values, m, specific, shared):
        options = [(z,) for z in Z] if specific else [(0, 1, 2), (3, 5)]
        sides = (0, 1)
        if values is listed:
            if m in forced:
                options = [(0,), (1,), (2,)]
            if m in (10, 22, 28, 40):
                options = [(0, 1, 2)]
            if m in region:
                choice = (
                    (region[m],)
                    if specific
                    else (region[m], region[m] + 1, region[m] + 2)
                )
                if choice == (3, 4, 5):
                    choice = (3, 5)
                assert choice in options
                options = [choice]
            if m in binary:
                sides = [binary[m]]
        return max(
            sum(
                values[z, 2, m]
                + (values[z, 0, m] + values[z, 1, m] if shared else values[z, s, m])
                for z in zs
            )
            for zs in options
            for s in sides
        )

    costs = {m: charge(listed, m, not m % 3, m % 4 != 0) for m in whole.labels}
    fee = F(sum(costs.values()), S)
    tail = sum(rem[j, b] * charge(rates, b, j, False) for j, b in rem)
    # First maximize over the specific coefficients. Then use the common cells.
    common = [[F(0)] * 96 for _ in range(2)]
    cell = [F(0)] * 96
    gain = 0
    for i in range(96):
        for s in (0, 1):
            common[s][basic[i]] += (
                mu[i]
                / mu[basic[i]]
                * sum(weights[z][i] for z in range(3 * s, 3 * s + 3))
            )
    for h, permutation, a in masks:
        direct, w, maximum, sup = coupon(h)
        if direct:
            assert min(permutation[:3]) >= 3 or max(permutation[:3]) < 3
        gain += a * G[h]
        for i in range(96):
            cell[i] += F(a * sup[i], 6 * B)
        for i in pos:
            for j, z in enumerate(permutation):
                if z == 4:
                    continue
                q = F(a * w[j][i], B)
                weights[z][i] -= q
                if direct:
                    common[z // 3][basic[i]] -= q * mu[i] / mu[basic[i]]
            if not direct:
                for s in (0, 1):
                    common[s][basic[i]] -= F(a * maximum[i], B) * mu[i] / mu[basic[i]]
    for i in pos:
        rho = max(F(0), *(w[i] for w in weights))
        cell[i] += rho
        for s in (0, 1):
            common[s][basic[i]] -= rho * mu[i] / mu[basic[i]]
    for i, (_, b, *_) in enumerate(T):
        if not b:
            cell[i] += max(F(0), common[0][i], common[1][i])
    high = (sum(r * u for r, u in zip(cell, K)) + E * max(cell) - gain) / S
    margin = (demand - fee - tail - high) / norm
    return margin


def tags(objects):
    return [tuple(o.tags[z] for o in objects) for z in range(6)]


def check_domains():
    reference = tags((X, *halves))
    assert reference[0] == reference[1]
    count = 0
    for a in (11, 35):
        for b in range(2, 72, 8):
            for c in range(46 - a, 108, 36):
                actual = tags(domain(a, b, c))
                assert sorted(reference[:3]) == sorted(actual[:3])
                assert reference[3:] == actual[3:]
                count += 1
    assert count == 54
    print("Matching domains", count)


def visit(node, region, binary):
    if len(node) == 2 and type(node[0]) == int:
        m, kids = node
        assert m in (30, 42, 60, 66, 96) and m not in region
        options = [0, 1, 2]
        if all(z > 1 for z in region.values()):
            options.remove(1)
        assert sorted(kids) == list(map(str, options))
        for z in options:
            yield from visit(kids[str(z)], {**region, m: z}, binary)
        return
    assert type(node) == list
    margin = verify(node, region, binary)
    assert margin > 0, (region, binary, margin)
    yield margin, sum(k[0] == "p" for k, v in node), sum(k[0] == "W" for k, v in node)


def run():
    check_domains()
    trees = json.load(gzip.open(here / "cert.json.gz", "rt"))
    assert len(trees) == 2
    for side, tree in enumerate(trees):
        rows = list(visit(tree, {}, {28: 0, 60: 0, 40: side}))
        print(
            "Half at 40",
            side,
            "leaves",
            len(rows),
            "tests",
            sum(b for a, b, c in rows),
            "masks",
            sum(c for a, b, c in rows),
            "margin floor at 10^15",
            int(min(a for a, b, c in rows) * 10**15),
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
