"""Check the two-prime table and the exceptional classes."""

import sys
from pathlib import Path
from high import mult, primes, tail
from fractions import Fraction as F
from triples.check import power, factors, primes as ps, small
from itertools import product, combinations_with_replacement
from math import prod, gcd
from core import Q, classes, D, excess
from split.check import discount
from collections import defaultdict


def errors(q0):
    missing = F(35, 16)
    levels = [
        [2**i for i in range(1, 30)],
        [3**i for i in range(19)],
        [5**i for i in range(13)],
        [7**i for i in range(11)],
    ]
    for a, A in enumerate(levels[0], 1):
        for b, B in enumerate(levels[1], 1):
            for d, C in enumerate(levels[2], 1):
                for f, D in enumerate(levels[3], 1):
                    n = A * B * C * D
                    if n <= 10**9:
                        missing -= F(8 * a * b * d * f, 35 * n)
    mean = pairs = omitted = 0
    mgf = 1
    large = high = many = 0
    for p in primes(q0 + 1):
        c = mult(p)
        b = c if p <= 53 else F(1)
        t = c / p * (1 + b / (p - 1))
        v = c * b / (p - 1) ** 2
        large += t * missing * (1 + mean + pairs)
        high += t * F(35, 16) * omitted * (1 + mean)
        many += t * F(35, 16) * mgf * F(326, 3**25)
        omitted += c * b / (power(p, 10**6) * (p - 1))
        mgf *= 1 + c / p * (1 + 3 * b / (p - 3)) * 2
        pairs += mean * t + v
        mean += t
    return large, high, many


def weights(q0):
    for m in range(4, 1000001, 2):
        if ps[m + 1]:
            p = [t for t in factors(m) if t > 7]
            if len(p) < 3 or (len(p) == 3 and m % 3):
                continue
            w = (
                prod(
                    (
                        mult(x) * (mult(x) if x <= 53 and m % (x * x) == 0 else 1)
                        if x <= q0
                        else F(3)
                    )
                    for x in p
                )
                / m
            )
            yield m, w


def outside():
    # sorted cap groups: 11,13,17,19,23,29,31,37,41,43,..,53 ; 59..89 ; 97..127 ; 131..709 ; p>709
    groups = []
    for p0, p1, c in [
        (11, 11, 157),
        (13, 13, 162),
        (17, 17, 170),
        (19, 19, 174),
        (23, 31, 191),
        (37, 41, 212),
        (43, 53, 230),
        (59, 89, 239),
        (97, 127, 230),
        (131, 709, 200),
        (719, 1000, 300),
    ]:
        groups.append((p0, p1, F(c, 100), [x for x in primes(p1 + 1) if p0 <= x]))
    ratios = sorted([c / p for low, hi, c, pr in groups for p in pr], reverse=True)
    assert prod(ratios[:5]) / 2 < F(1, 50000)
    maxw, wit = 0, 0
    for k in (3, 4):
        for ids in combinations_with_replacement(range(len(groups)), k):
            ps = []
            for i in set(ids):
                ps += groups[i][3][: ids.count(i)]
            if len(ps) != k:
                continue
            for e in product((1, 2), repeat=k):
                y = prod(
                    (mult(p) if p <= 709 else F(3)) ** (a if p <= 53 else 1)
                    for p, a in zip(ps, e)
                )
                m = (6 if k == 3 else 2) * prod(p**a for p, a in zip(ps, e))
                w = y / max(m, 10**6)
                if w > maxw:
                    maxw = w
                    wit = ps, e, m
    assert maxw < F(1, 50000)


def penalty(limit, den):
    tables = []
    vals = defaultdict(list)
    for m, w in weights(709):
        if w > F(1, den):
            assert isinstance(w, F)
            vals[gcd(m, Q)].append(w)
    for g, ws in vals.items():
        length = Q // g
        ws.sort(reverse=True)
        s = [F(0)]
        for w in ws:
            s.append(s[-1] + w)
        row = []
        i = 0
        for k in range(length + 1):
            while i < len(ws) and ws[i] * k * den > length:
                i += 1
            r = s[i] * k / length - F(i, den)
            row.append(-((-D * r) // 1))
        tables.append((classes(Q, g), row))
    fixed = -((-D * limit) // den)

    def cost(U):
        result = fixed
        for parts, row in tables:
            length = Q // len(parts)
            low = length
            for part in parts:
                low = min(low, (U & part).bit_count())
                if not low:
                    break
            result += row[length - low]
        return result

    return cost


def read(filename):
    xs = {}
    for line in Path(filename).read_text().splitlines():
        d, s = map(int, line.split())
        assert d not in xs and s >= 0
        xs[d] = F(s, 10**15)
    assert set(xs) == {i for i in range(2, Q + 1, 2) if Q % i == 0}
    return xs


if __name__ == "__main__":
    xs = read(sys.argv[1])
    ys = read(sys.argv[2])
    outside()
    raw = small() + sum(xs.values()) + sum(ys.values()) + sum(errors(709)) + sum(tail())
    print("stages", sum(xs.values()), sum(ys.values()), flush=True)
    print("raw", float(raw), flush=True)
    target = F(157900, 10**6)
    assert raw < 1 + target
    result = excess(xs, target, penalty(150, 50000), leaf_bonus=discount)
    print("discount", result, flush=True)
    assert result >= target
    final = raw - result + F(3, 50000)
    assert final < 1
    print("upper with 153 exceptions", float(final))
    print("PASS")
