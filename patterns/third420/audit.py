"""Recompute the low-axis widths by splitting the measure at 5 explicitly."""

from collections import Counter
from functools import cache
from fractions import Fraction as Q
import gzip
from itertools import product
import json
import check

here = check.here
if not __debug__:
    raise RuntimeError("Assertions required")


def mean(x):
    return sum(x, Q()) / len(x)


@cache
def entry(counts, caps, z, active):
    g, h, k = (Q(1000, 1000 - c) for c in caps)

    def surviving(length, gamma, p):
        return min(Q(1), max(gamma / p, gamma * (1 - length)))

    a, b, c = counts
    A = surviving(a, g, 5)
    C = surviving(c, k, 11)
    B = surviving(b, h, 7)
    restricted = surviving(b + Q(1 + z, 7), h, 7)
    one = surviving(b + Q(1, 7), h, 7)
    layers = [(min(A, (2 + z) * g / 5), one - restricted)]
    layers += [(min(A, (2 + z - active) * g / 5), B - one)]
    for outside, delta in layers:
        assert g / 5 <= outside <= A and delta >= 0

    def rank(bit, width, gamma, p):
        return gamma if bit else (width - gamma / p) * p / (p - 1)

    def coeff(i, j, t):
        x = rank(i, A, g, 5) * rank(j, restricted, h, 7)
        if not j:
            x += sum(
                rank(i, outside, g, 5) * delta * 7 / 6 for outside, delta in layers
            )
        return x * rank(t, C, k, 11)

    vals = {bits: coeff(*bits) for bits in product(range(2), repeat=3)}
    vals[None] = (
        A * restricted + sum(outside * delta for outside, delta in layers)
    ) * C
    assert min(vals.values()) >= 0
    return vals


def lengths(z, q, y, s, h, p, j, X):
    # Moduli divided by their powers of two and three.
    fives = [5, 125]
    if z == 0:
        fives.extend([5, 25])
    if q == s:
        fives.append(5)
    if z == 0 and q % 2 == h:
        fives.append(5)
    if q % 2 == p:
        fives.append(25)
    if z == j and y == X:
        fives.append(5)
    a = sum(Q(1, m) for m in fives)
    b = Q((q % 2 == 0) + z * (1 + (y % 3 == 0)), 7)
    return a, b, Q(1 + z, 11)


def audit(z, l, u, key, caps):
    w, fees = check.weights(z, l, u, key, caps, 81)
    mixed = check.bands(z, l, u, key, caps[0])
    s, h, p, j = map(int, key)
    high, pure = Counter(), Counter()
    for X in range(9 if z == j == 1 else 1):
        rows = [
            [
                lengths(z, q, y, s, h, p, j, X)
                for q in range(4)
                if q % (2 ** (l - 1)) == u
            ]
            for y in range(9)
        ]
        excess = sum(max(0, a - 1) for row in rows for a, _, _ in row)
        assert excess == Q(88, 1000) * (
            z == 0 and key == "1110" and 1 % (2 ** (l - 1)) == u
        )
        for t in range(l, 5):
            n = 2 ** (4 - t)

            def band(row):
                return mean(row[n // 2 : n])

            def loss(a):
                return max(
                    Q(),
                    Q(
                        1000 * min(a, Q(3 if j == z == 1 else 4, 5)) - caps[0],
                        1000 - caps[0],
                    ),
                )

            vals = sorted(
                band(sorted(loss(a) for a, _, _ in row for _ in range(2)))
                for row in rows
            )
            assert mixed[0][t - 1] == vals[0] and mixed[1][t - 1] == mean(vals[3:])
        qs = [q for q in range(4) if q % (2 ** (l - 1)) == u]
        tagged = [
            [entry(x, caps, z, z * (q % 2)) for q, x in zip(qs, row)] for row in rows
        ]
        for bits in tagged[0][0]:
            data = [
                sorted((r[bits] for r in row for _ in range(2)), reverse=True)
                for row in tagged
            ]
            for t in range(1 if bits is None else l, 5):
                n = 2 ** (4 - max(t, l))
                start = 0 if bits is None else n // 2
                vals = sorted(mean(row[start:n]) for row in data)
                if bits is None:
                    pure[t, False] = max(pure[t, False], vals[-1])
                    pure[t, True] = max(pure[t, True], mean(vals))
                else:
                    high[t, bits, False] = max(high[t, bits, False], vals[-1])
                    high[t, bits, True] = max(high[t, bits, True], mean(vals[:6]))
    assert fees == pure and w == high


def run():
    counts = Counter()
    jobs = set()
    special = Counter()
    files = check.files(here)
    for path in files:
        cut, key = path.stem.split("-")
        for k, v in json.load(gzip.open(path)):
            counts[k[0]] += 1
            if k[0] != "p":
                continue
            req, flag = check.request(cut, k, key)
            special[flag] += 1
            assert bool(flag) == (k[1] == 1 and Q(2000, 7 * (1000 - k[5])) <= 1)
            z, l, u = k[1:4]
            assert (flag == 2) == (bool(flag) and l >= 2 and u % 2 == 1 and k[4] <= 600)
            if z < 2:
                jobs.add((z, l, u, key[:4], req[1]))
    for job in sorted(jobs):
        audit(*job)
    print("files", len(files), dict(counts))
    print("ordinary, double, nested tests", *(special[k] for k in range(3)))
    print("sets of widths", len(jobs))
    print("PASS")


if __name__ == "__main__":
    run()
