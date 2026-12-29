"""Audit the symmetries, physical widths, and integrated intersection credits."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ninth555T import check

here = check.here


def addresses():
    counts = Counter()
    for r, s, a, h, t, j in product(
        range(4), (*range(8), 9), range(3), range(2), range(3), range(9)
    ):
        # Normalize the eighth within the half of 28. The sibling quarters
        # on that side can be exchanged without moving the quarter of 40.
        if s == 9:
            binary = "49"
        elif s % 2:
            binary = f"4{s%4}"
        else:
            slot = r ^ (s % 4)
            binary = f"{6 if slot%2 else slot}0"
        # Normalize 198 to third 0 or 1. In a third the three possible
        # ninths at 378 are interchangeable.
        swap = lambda x: 3 - x if a == 2 and x else x
        counts[binary, swap(a), h, swap(t), swap(j % 3)] += 1
    assert sum(counts.values()) == 5832
    assert set(counts) == set(
        product(
            ("00", "20", "60", "41", "43", "49"), range(2), range(2), range(3), range(3)
        )
    )
    return counts


@cache
def direct(z, q, j, binary, a, h, t, k):
    r, s = map(int, binary)
    fives = [125, 5]
    sevens = [28] if q in (0, 2, 4, 6) else []
    elevens = [22]
    if q in (1, 5):
        fives.append(5)
    if q in (1, 3, 5, 7):
        fives.append(25)
    if q == s:
        sevens.append(112)
    if q % 4 == r:
        elevens.append(88)
    if z == 0:
        fives.extend((5, 25))
        if j == 0:
            fives.append(5)
    else:
        if q % 2:
            fives.append(5)
        sevens.append(42)
        if j in (0, 3, 6):
            sevens.append(126)
        if j == k:
            sevens.append(378)
        elevens.append(66)
        if j % 3 == a:
            elevens.append(198)
        if j % 3 == t and q % 2 == h:
            elevens.append(396)
    return sum(1000 // x for x in fives), len(sevens), len(elevens)


@cache
def integral(z, parity, L, b, c, caps):
    d, e, f = (Q(x, 1000) for x in caps)
    v = Q(1, 5) / (1 - d)
    r = Q(1, 7) / (1 - e)
    full = max(v, min(Q(1), (1 - Q(L, 1000)) / (1 - d)))
    seven = lambda i: max(Q(), Q(b + i, 7) - e) / (1 - e)
    eleven = lambda i: max(Q(), Q(c + i, 11) - f) / (1 - f)
    U = seven(0)
    V = eleven(0)
    # Construct the two parts of the joint zero width directly.
    M = min(full, (2 + int(z == 1 and not parity)) * v)
    inner = 1 - r - seven(2 - z)
    outer = 1 - r - U
    assert 0 <= inner <= outer and 0 <= v <= M
    joint = (full - v) * outer - ((full - v) * inner + (M - v) * (outer - inner))
    # For two ordered lengths, the extrema after spending the available
    # reduction are the equal split and the most unequal possible split.
    limit = Q(4, 5) * v
    budget = min((2 - z) * limit, max(Q(), d - Q(L, 1000)) / (1 - d))
    if z:
        cases = [(v - budget,)]
    else:
        cases = [
            (v - u, v - budget + u) for u in (budget / 2, max(Q(), budget - limit))
        ]

    def integrate(lengths):
        assert all(v / 5 <= x <= v <= full for x in lengths)
        total = Q()
        left = Q()
        for right in sorted(set((*lengths, v, full))):
            x = seven(sum(right <= t for t in lengths))
            y = eleven(int(z == 1 and right <= v))
            total += (right - left) * (V * x + U * y - U * V)
            left = right
        return total

    credit = min(map(integrate, cases))
    return 1 - full, U, V, joint, credit


def locations(tag):
    e, o, a, h, t = map(int, tag)
    code = (1, 0, 1, 1, 0, 0, 0, e, o, a, h, t)
    alternatives = {
        88: {2 * q for q in range(4) if (e == 4 or e == 6 and q in (1, 3) or e == q)},
        112: {2 * o} if o < 8 else set(range(1, 16, 2)),
        396: {r for r in range(4, 36, 6) if h == 2 or r % 4 == 2 * h},
        420: {0, 4, 6, 10},
    }
    for m, mod in ((88, 8), (112, 16), (396, 36), (420, 12)):
        assert {
            r for r in range(mod) if check.allowed(m, r, code, None, "555T")
        } == alternatives[m]
    for z, q, j, k in product(range(2), range(8), range(9), range(9)):
        expect = direct(z, q, j, tag[:2], a, h, t, k)
        # Permuting the last ternary digit preserves all other conditions.
        if z:
            assert expect == direct(
                z, q, (j - 3 * (k // 3)) % 9, tag[:2], a, h, t, k % 3
            )
        assert check.widths(z, q, j, (e, o, a, h, t, k)) == expect


def transcript(stem):
    lines = (here / (stem + ".txt")).read_text().splitlines()
    assert lines[0] == "case tests base credit total"
    data = {}
    for line in lines[1:]:
        tag, *fields = line.split()
        assert tag not in data
        n, base, credit, total = map(int, fields)
        assert base + credit == total and total > 0 and credit >= 0
        data[tag] = n, credit, total
    return data


@cache
def average(z, level, r, caps, tag, k):
    triple = tuple(map(int, tag))
    a, h, t = triple[2:]
    total = Q()
    for q, j in product(range(8), range(9)):
        if q % 2 ** (level - 1) != r:
            continue
        L, b, c = direct(z, q, j, tag[:2], a, h, t, k)
        value = integral(z, q % 2, L, b, c, caps)
        if k < 3:
            assert check.physical(z, q, j, caps, (*triple, k)) == value
        total += value[-1]
    return total / 432


def measure(tag, cert):
    total = Q()
    weight = n = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        _, z, level, r, d, e, f, order = row
        n += 1
        weight += v
        if z in (0, 1):
            values = [
                average(z, level, r, (d, e, f), tag, k)
                for k in (range(9) if z else (0,))
            ]
            assert all(x == values[i % 3] for i, x in enumerate(values))
            total += v * min(values)
    check.physical.cache_clear()
    return n, total * 10**15 // weight


def main():
    tags = addresses()
    names = Counter()
    for (binary, a, h, t, k), count in tags.items():
        name = binary + (f"{a}{h}{t}" if binary in ("00", "20") else "323")
        names[name] += count
    sources = {tag: ("00102" if tag.startswith("00") else tag) for tag in names}
    assert len(names) == 28 and len(set(sources.values())) == 17
    files = {p.stem: json.load(gzip.open(p)) for p in here.glob("*.gz")}
    assert set(files) == set(sources.values())
    columns = [transcript(mode) for mode in ("fast", "signed")]
    assert all(set(table) == set(names) for table in columns)
    records = Counter(key[0] for cert in files.values() for key, value in cert)
    calls = Counter()
    for tag in sorted(names):
        locations(tag)
        cert = files[sources[tag]]
        record = measure(tag, cert)
        calls.update(key[0] for key, value in cert)
        for table in columns:
            assert table[tag][:2] == record
    floors = [min(row[2] for row in table.values()) for table in columns]
    delta = [columns[1][k][2] - columns[0][k][2] for k in names]
    assert 0 <= min(delta) <= max(delta) <= 1
    print(
        "addresses", sum(names.values()), "files", len(files), "evaluations", len(names)
    )
    for label, totals in (("records", records), ("evaluated", calls)):
        print(label, sorted(totals.items()))
    print(
        "physical types",
        integral.cache_info().currsize,
        "ninth sums",
        average.cache_info().currsize,
    )
    print("minimum", *floors, "difference", min(delta), max(delta))
    print("PASS")


if __name__ == "__main__":
    main()
