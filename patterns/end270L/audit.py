"""Enumerate the directions, active lengths, rank bounds and intersection savings."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, prod
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import check

n = check.n
code = (1, 0, 1, 1, 0, 0, 0, 4, 8, 3, 2, 3)
bits = tuple(product(range(2), repeat=3))


def cases():
    # Before normalization choose the half of 28, the quarter of 40,
    # and the halves of 60 and 100 independently.
    all_cases = Counter()
    for region, r, t, h, p in product(range(2), range(2), range(4), range(2), range(2)):
        side = (t - r) % 2
        shift = (side - t) % 4
        assert (r + shift) % 2 == 0 and (t + shift) % 4 == side
        tag = f"{region}{side}{(h+shift)%2}{(p+shift)%2}"
        all_cases[tag] += 1
    assert len(all_cases) == 16 and set(all_cases.values()) == {4}
    keep = {k: v for k, v in all_cases.items() if not k.endswith("111")}
    assert set(all_cases) - set(keep) == {"0111", "1111"}
    assert len(keep) == 14 and sum(keep.values()) == 56
    return keep


def addresses(tag):
    region, s, h, p = map(int, tag)

    def accept(m, x):
        if m in (30, 150, 210):
            return x % 6 == 0
        if m in (42, 66, 126, 198, 330, 378, 396, 462):
            return x % 6 == 4
        if m == 270:
            return x % 6 == 4 * region
        if m == 420:
            return x % 6 in (0, 4)
        if m == 28:
            return x % 4 == 0
        if m == 40:
            return x % 8 == 2 * s
        if m == 60:
            return x % 6 == 4 and x % 4 == 2 * h
        if m == 100:
            return x % 4 == 2 * p
        if m in (10, 22, 70, 88, 250):
            return x % 2 == 0
        return True

    labels = set(n.core.mixed) | set(n.core.domain("555T")[0][1])
    assert len(labels) == 544 and {112, 270, 378, 396, 420} <= labels
    for m in labels:
        g = gcd(m, 144)
        expected = {x % g for x in range(144) if accept(m, x)}
        actual = {r for r in range(g) if n.allowed(m, r, code, None, "555T")}
        assert actual == expected and actual


def ternary():
    # Independently enumerate the third of 126, ninth of 378 and ninth of 270.
    # In region 1 the width of 270 is unused, so its address remains free.
    counts = Counter()
    for z, a, b, c in product(range(2), range(3), range(9), range(9)):
        k = (b - a) % 3
        shift = (k - b) % 9
        assert (a + shift) % 3 == 0 and (b + shift) % 9 == k
        assert sorted((j + shift) % 9 for j in range(9)) == list(range(9))
        # The ninth in region 0 can be shifted separately.
        counts[z, k, (c + shift) % 9 if z else 0] += 1
    assert sum(counts.values()) == 486 and len(counts) == 30
    return counts


@cache
def outside(z, q, s, h):
    # Rename the digits of 10 and G to 0 and 1. Each of 30, 40, 60 differs
    # from both, but the three remaining digits can coincide.
    possible = set()
    for a30, a40, a60 in product((2, 3, 4), repeat=3):
        banned = {0, 1}
        if z == 0:
            banned.add(a30)
        if q % 4 == s:
            banned.add(a40)
        if z == 1 and q % 2 == h:
            banned.add(a60)
        possible.add(5 - len(banned))
    return max(possible)


@cache
def lengths(tag, z, q, j, k):
    region, s, h, p = map(int, tag)
    fives = {10, 250}
    sevens = set()
    elevens = {22}
    if q in (0, 2, 4, 6):
        sevens.add(28)
    if q % 2 == p:
        fives.add(100)
    if q % 4 == s:
        fives.add(40)
    if z == 0:
        fives.update((30, 150))
        if not region and not j:
            fives.add(270)
    else:
        if q % 2 == h:
            fives.add(60)
        sevens.add(42)
        elevens.add(66)
        if j in (0, 3, 6):
            sevens.add(126)
        if j == k:
            sevens.add(378)
    return sum(1000 // gcd(m, 125) for m in fives), len(sevens), len(elevens)


@cache
def integrate(z, L, b, c, other, caps):
    g, h, k = (Q(1000, 1000 - d) for d in caps)
    u, v, w = g / 5, h / 7, k / 11
    full = max(u, min(Q(1), g * (1 - Q(L, 1000))))
    R = lambda a: min(Q(1), h * (1 - Q(b + a, 7)))
    T = lambda a: min(Q(1), k * (1 - Q(c + a, 11)))
    V = R(0)
    W = T(0)
    Y = R(2 - z)
    M = min(full, other * u)
    assert 0 < u <= M <= full and 0 < v <= Y <= V and 0 < w <= W
    # Integrate the available 7 widths over all 5 and then off G.
    inside = (full - u) * (Y - v) + (M - u) * (V - Y)
    pure = (full * Y + M * (V - Y)) * W
    loss = (full - u) * (V - v) - inside

    def high(mask):
        widths = [
            Q(1) if flag or t == 1 else (x - t) / (1 - t)
            for flag, t, x in zip(mask, (u, v, w), (full, V, W))
        ]
        pair = widths[0] * widths[1]
        if mask[:2] == (0, 0) and u < 1 and v < 1:
            pair = inside / ((1 - u) * (1 - v))
        return pair * widths[2]

    # Spend the spare capacity on the shorter of the two targets first.
    spare = max(Q(), g * (Q(caps[0] - L, 1000)))
    targets = []
    for _ in range(2 - z):
        amount = min(4 * u / 5, spare)
        targets.append(u - amount)
        spare -= amount
    credit = last = Q()
    for end in sorted(set(targets + [u, full])):
        x = 1 - R(sum(t >= end for t in targets))
        y = 1 - T(int(z and end <= u))
        credit += (end - last) * ((1 - W) * x + (1 - V) * y - (1 - V) * (1 - W))
        last = end
    return (1 - full, 1 - V, 1 - W, loss, credit), pure, tuple(map(high, bits))


def band(values, a):
    width = 2 ** (4 - a)
    return sum(values[width // 2 : width], Q()) / max(1, width // 2)


def rectangle(tag, z, level, u, caps):
    _, s, h, _ = map(int, tag)
    columns = [q for q in range(8) if q % 2 ** (level - 1) == u]
    W, F = Counter(), Counter()
    credits = []
    for k in range(9) if z else (0,):
        cells = []
        for j in range(9):
            row = []
            for q in columns:
                L, b, c = lengths(tag, z, q, j, k)
                assert n.widths(z, q, j, (*code[7:], k)) == (L, b, c)
                other = outside(z, q, s, h)
                assert n.outside_digits(z, q) == other
                point = integrate(z, L, b, c, other, caps)
                if k < 3:
                    assert point[0] == n.physical(z, q, j, caps, (*code[7:], k))
                row.append(point)
            cells.append(row)
        credits.append(sum(x[0][4] for row in cells for x in row) / 432)
        if k >= 3:
            assert credits[k] == credits[k % 3]
            continue
        H = []
        for a in range(1, 5):
            ordered = sorted(band(sorted(x[0][0] for x in row), a) for row in cells)
            H.append((ordered[0], sum(ordered[3:]) / 6))
            limit = 2 ** (4 - max(level, a))
            pure = [sum(sorted(x[1] for x in row)[-limit:]) / limit for row in cells]
            F[a, False] = max(F[a, False], max(pure))
            F[a, True] = max(F[a, True], sum(pure) / 9)
        for i, mask in enumerate(bits):
            for a in range(level, 5):
                ordered = sorted(
                    band(sorted((x[2][i] for x in row), reverse=True), a)
                    for row in cells
                )
                W[mask, a, False] = max(W[mask, a, False], max(ordered))
                W[mask, a, True] = max(W[mask, a, True], sum(ordered[:6]) / 6)
    expect = tuple(zip(*H)), dict(W), dict(F), min(credits)
    assert expect == n.envelope(z, level, u, caps, code)
    return min(credits)


def reports(mode):
    rows = (here / (mode + ".txt")).read_text().splitlines()
    assert rows[0] == "case tests base credit total"
    result = {}
    for line in rows[1:]:
        tag, count, base, credit, total = line.split()
        assert tag not in result
        assert int(base) + int(credit) == int(total) > 0 and int(credit) >= 0
        result[tag] = (int(count), int(credit), int(total))
    return result


def main():
    directions = cases()
    triples = ternary()
    assert set(directions) == {p.stem for p in here.glob("*.gz")}
    fast, signed = map(reports, ("fast", "signed"))
    assert set(fast) == set(signed) == set(directions)
    counts = Counter()
    differences = []
    for tag in sorted(directions):
        check.configure(tag)
        n.envelope.cache_clear()
        n.physical.cache_clear()
        addresses(tag)
        cert = json.load(gzip.open(here / (tag + ".gz")))
        record = Counter(k[0] for k, v in cert)
        counts.update(record)
        rates = Counter()
        weight = 0
        for key, v in cert:
            if key[0] == "p":
                _, z, l, u, d, e, f, order = key
                weight += v
                if z < 2:
                    rates[z, l, u, (d, e, f)] += v
        counts["rectangles"] += len(rates)
        value = sum(v * rectangle(tag, *test) for test, v in rates.items())
        credit = value * 10**15 // weight
        for data in (fast, signed):
            assert data[tag][:2] == (record["p"], credit)
        differences.append(signed[tag][2] - fast[tag][2])
    assert min(differences) >= 0 and max(differences) <= 8
    print(
        "directions",
        sum(directions.values()),
        "files",
        len(directions),
        "ternary",
        sum(triples.values()),
    )
    print("records", sorted(counts.items()))
    print("physical types", integrate.cache_info().currsize)
    print(
        "minimum",
        min(row[2] for row in fast.values()),
        min(row[2] for row in signed.values()),
    )
    print("difference", min(differences), max(differences))
    print("PASS")


if __name__ == "__main__":
    main()
