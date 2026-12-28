"""Exact check of every mixed order in the 555T relaxation."""

from collections import Counter
from functools import cache
from itertools import groupby
from math import prod, gcd, lcm
from pathlib import Path
import json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier0100.menu import caps, words
from loss0100.confirm import (
    Q,
    S,
    P,
    mixed,
    cells,
    tail,
    tables,
    forms,
    mass,
    high_profile,
    refined_profile,
    revised,
    regions,
    domain,
    discounts,
    high_ratio,
    cylinder_discount,
)
from trim162.confirm import activities, histogram
from kernel import depth, area, A, J, experiment
from loss0100.occupancy import strips, losses
from rebuild import base

checked = (
    "0000100",
    "0001100",
    "0100000",
    "0100003",
    "0100100",
    "0100103",
    "0100300",
    "0100500",
    "0101000",
    "0101100",
    "0101103",
)
assert set(checked) <= set(words)
scale = 10**11
D = domain("555T")
assert len(cells) == 96 and len(forms) == 604
assert len(mixed) == 517 and len(tail) == 16 and len(D[0][1]) == 27
assert all(D[z][1].keys() == D[0][1].keys() for z in regions)


def specific(m):
    return m % 3 == 0 if type(m) == int else bool(m[0])


def validate(word, point, K):
    raw, values = point
    loc = {}
    for m, pairs in raw:
        if type(m) == list:
            assert len(m) == 2 and all(type(t) == int for t in m)
            m = tuple(m)
        else:
            assert type(m) == int
        assert m not in loc
        allowed = regions if specific(m) else (0, 3)
        assert all(
            type(z) == type(v) == int and v > 0 and z in allowed for z, v in pairs
        )
        assert sum(v for z, v in pairs) == scale and len(dict(pairs)) == len(pairs)
        loc[m] = dict(pairs)
    assert all(len(d) == 1 for m, d in loc.items() if m not in mixed)
    assert set(loc) == set(mixed) | set(tail) | set(D[0][1])
    fixed = {10: 0, 28: 0, 40: 0}
    fixed.update(zip((30, 42, 22, 60, 66, 70, 88), map(int, word)))
    assert all(loc[m] == {z: scale} for m, z in fixed.items())
    assert len(values) == 6 and values[2] == values[4] == []
    X = {}
    for z in range(6):
        if z in regions:
            assert len(values[z]) == 96
            X[z] = dict(zip(cells, values[z]))
        else:
            X[z] = {i: X[3 * (z // 3)][base(i, b=0)] for i in cells}
        assert all(type(v) == int and v >= 0 for v in X[z].values())
        for f in forms:
            assert sum(X[z][i] * s for i, s in f) >= 0
    for i in cells:
        j = base(i, b=0)
        B = [X[z][j] for z in (0, 3)]
        assert all(X[z][j] == B[z // 3] for z in X)
        excess = [X[z][i] - B[z // 3] for z in X]
        assert min(excess) >= 0
        assert (sum(B) + sum(excess)) * S * mass(i) <= scale * K[i]
    return loc, X


def ticks(p, n):
    return [1000 * p ** (n - i) for i in range(n + 1)]


assert P == (5, 7, 11) and depth == [7, 6, 5]
U, V, W = [ticks(p, n) for p, n in zip(P, depth)]
unit = U[1] - U[2]
assert all(i <= 3 and j <= 3 for a, b, k, i, j in mixed.values() if i and j)


def transform(order, weights, shape):
    # A weighted sum of ordered increments equals a sum of prefix values
    # times successive differences of the weights. Drop zero-weight labels.
    single, ordinary, outer, inner, bands = (Counter() for _ in range(5))
    for (a2, a3), (n, _) in histogram(shape, A, J).items():
        active = (m for m in order if mixed[m][0] <= a2 and mixed[m][1] <= a3)
        groups = [(w, list(g)) for w, g in groupby(active, weights.__getitem__)]
        # a is the singleton length in ticks, t counts rank-one targets.
        # Each rank of 5 has a pair state (x, y, r) with the two
        # single-axis lengths and the list of simultaneous depths.
        a, t = 0, 0
        state = [(0, 0, ())] * len(U)
        for (w, group), smaller in zip(groups, [q for q, _ in groups[1:]] + [0]):
            wt = (w - smaller) * n
            assert wt > 0
            for m in group:
                k, i, j = mixed[m][2:]
                if not i + j:
                    a += U[k]
                    continue
                for h in range(k, len(U)):
                    if h == 1 and (k, i, j) == (1, 1, 0):
                        t += 1
                        continue
                    x, y, r = state[h]
                    if i * j:
                        r = r + ((i, j),)
                    elif i:
                        x += V[i]
                    else:
                        y += W[j]
                    state[h] = x, y, r
            single[a] += wt
            (outer if a2 == 1 else inner)[state[0]] += wt
            bands[a, t, state[1]] += wt
            for h in range(2, len(U)):
                ordinary[state[h]] += wt * (U[h] - (U[h + 1] if h + 1 < len(U) else 0))
    return single, ordinary, outer, inner, bands


@cache
def jumps(r):
    # The only simultaneous positive depths in the 7,11 pair are 1,2,3.
    return tuple(
        sum(min(V[i], s) * min(W[j], t) for i, j in r) for s in V[1:4] for t in W[1:4]
    )


def pair(state, b, c):
    px, py, r = state
    x, y = px - b, py - c
    # In kernel.experiment's maximization over (s,t), the best t is
    # W[0]-c if x>=0, else we may stop at W[1]. Likewise for s.
    val = max(x, 0) * (W[0] - c) + max(y, 0) * (V[0] - b)
    if not r:
        return val
    N = jumps(r)
    if x >= 0 and y >= 0:
        return val + N[0]
    if x >= 0:
        return val + max(0, *(N[3 * i] + y * s for i, s in enumerate(V[1:4])))
    if y >= 0:
        return val + max(0, *(N[i] + x * t for i, t in enumerate(W[1:4])))
    return max(0, *(n + x * W[j % 3 + 1] + y * V[j // 3 + 1] for j, n in enumerate(N)))


def prices(z, sixty, menu, order, weights, discounts=discounts):
    single, ordinary, outer, inner, bands = transform(order, weights, D[z][0])
    B = max(c[1] for c in menu) * 7**6
    C = max(c[2] for c in menu) * 11**5
    for d, group in groupby(sorted(menu), lambda c: c[0]):
        cut = d * 5**7
        L = U[0] - cut
        H, h, h2, h3 = discounts(d, z, sixty)
        assert h == h2 == h3 and 0 <= h <= H <= losses(d)[4]
        # A factor two clears denominators of the rank-zero adjustments.
        terms = Counter()
        for table, factor in ((outer, L - U[1] - L * H), (inner, L - U[1] - L * h)):
            fact = 2 * factor
            assert fact >= 0 and int(fact) == fact
            for key, n in table.items():
                terms[key] += n * int(fact)
        # At rank one interpolate the surviving target count between
        # consecutive integers after using the spare singleton capacity.
        for (a, t, (x, y, r)), n in bands.items():
            full, part = divmod(max(0, t * unit + min(0, a - cut)), unit)
            terms[x + full * V[1], y, r] += 2 * n * (unit - part)
            if part:
                terms[x + (full + 1) * V[1], y, r] += 2 * n * part
        # Ranks >=2 contribute independently of the first cap.
        for key, n in ordinary.items():
            terms[key] += 2 * n
        # Terms whose two coordinates stay nonnegative for this entire
        # menu have their maxima at the upper corner. Sum those first.
        x0 = y0 = n0 = total = 0
        residual = []
        for state, n in terms.items():
            x, y, r = state
            if x >= B and y >= C:
                total += n
                x0 += n * x
                y0 += n * y
                n0 += n * jumps(r)[0]
            else:
                residual.append((state, n))
        singleton = 2 * sum(n * max(0, a - cut) for a, n in single.items())
        for cap in group:
            b, c = cap[1] * 7**6, cap[2] * 11**5
            v, w = V[0] - b, W[0] - c
            full = (x0 - total * b) * w + (y0 - total * c) * v + n0
            low = (
                singleton * v * w
                + full
                + sum(n * pair(state, b, c) for state, n in residual)
            )
            yield cap, Q(low, 2 * area * L * v * w)


def margins(
    z, sixty, menu, loc, X, discounts=discounts, cylinder_discount=cylinder_discount
):
    shape, rounded = D[z]
    assert shape[1] == 5
    fees = {}
    for m, v in rounded.items():
        n = sum(min(t, 256 // gcd(m, 256)) for t in shape[0][: 243 // gcd(m, 243)])
        exact = Q(n, lcm(m, 256 * 243))
        assert -((-exact * S) // 1) == v
        fees[m] = exact
    w = {m: d.get(z if specific(m) else 3 * (z // 3), 0) for m, d in loc.items()}
    order = tuple(sorted((m for m in mixed if w[m]), key=lambda m: (-w[m], m)))
    profile = (high_profile if z < 3 else refined_profile)(shape)
    # high_ratio is independent of the ternary rank.
    H = Counter()
    for i in cells:
        H[base(i, b=0)] += X[z][i] * mass(i) * profile[i[:2]]
    demand = Q(scale * sum(shape[0]), 256 * 3 ** shape[1])
    assert all(
        len(k) == 3
        and all(type(t) == int and 0 <= t * p <= 1000 * (p - 1) for t, p in zip(k, P))
        for k in menu
    )
    cases = []
    for c, low in prices(z, sixty, menu, order, w, discounts):
        d = c[0]
        gamma = [Q(1000, 1000 - a) for a in c]
        discount = discounts(d, z, sixty)
        high = sum(v * high_ratio(i, gamma, discount) for i, v in H.items())
        pure = sum(
            w[m] * v * (1 - cylinder_discount(d, z, 1 if m % 4 == 2 else 0, sixty))
            for m, v in fees.items()
        )
        rem = sum(
            w[j, g]
            * v
            * prod(y for p, y in zip(P, gamma) if not g % p)
            * (1 - cylinder_discount(d, z, 0, sixty) if g % 5 else 1)
            for (j, g), v in tail.items()
        )
        gap = (low + high + pure + rem - demand) / scale
        assert type(gap) == Q
        cases.append((gap, z, c, low))
    assert len(cases) == len(menu)
    worst = min(cases)
    gap, _, c, low = worst
    # Independently check the minimizing triple of each region using
    # the signed events of loss0100.occupancy. Multiply counts by both
    # denominators so kernel.experiment rounds no marginal at all.
    denom = area * prod(p**k * (1000 - u) for p, k, u in zip(P, depth, c))
    factor = 2 * (1000 - c[0]) * denom
    events = [(n * factor, active) for n, active in activities(shape)]
    discount = discounts(c[0], z, sixty)
    for j, n, active in strips(shape):
        if discount[j]:
            size = factor * discount[j]
            assert size.denominator == 1 and int(size) % denom == 0
            events.append((-n * int(size), active))
    fees = experiment(c, 5, 0)(order, events)
    assert all(v >= 0 and v % S == 0 for v in fees.values())
    assert sum(w[m] * v for m, v in fees.items()) == low * S * factor
    return gap, z, c


def main():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    K, E = revised(note, update)
    assert E == 64
    menu = caps()
    counts = [len(menu[z]) for z in regions]
    assert counts == [218, 224, 236, 241]
    print("menus", counts, "tests per word", sum(counts))
    print("word split_labels minimum region caps")
    for word in checked:
        point = json.loads((here / (word + ".json")).read_text())
        loc, X = validate(word, point, K)
        gap, z, c = min(margins(z, int(word[3]), menu[z], loc, X) for z in regions)
        print(
            word,
            sum(len(d) > 1 for d in loc.values()),
            gap * 10**15 // 1,
            z,
            c,
            flush=True,
        )
        assert gap > 0
        jumps.cache_clear()
    print("PASS")


if __name__ == "__main__":
    main()
