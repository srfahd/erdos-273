"""Audit binary and ternary positions, widths, and the intersection integral."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from finishA555T import check


@cache
def children(z, q):
    # Rename the digits of 10, G and 30 to 0, 1 and 2.
    counts = set()
    for x, y, t in product(range(5), range(5), range(25)):
        if x in (0, 1, 2) or y in (0, 1, x) or t % 5 in (0, 1, 2, x, y):
            continue
        assert y == 2
        excluded = {0, 1}
        if z == 0:
            excluded.add(2)
        elif q % 2:
            excluded.add(y)
        if q % 4 == 1:
            excluded.add(x)
        remain = {u for u in range(25) if u % 5 not in excluded}
        if q % 2:
            remain.remove(t)
        counts.add(len(remain))
    assert len(counts) == 1
    return max(5, counts.pop())


@cache
def direct(z, q, j, e, o, a, h, t, k, use270=True, use126=True):
    # The entries are the binary and ternary projections of each class.
    pos = {
        10: (0, 0),
        22: (0, 0),
        28: (0, 0),
        30: (0, 0),
        40: (2, 0),
        42: (0, 1),
        60: (2, 1),
        66: (0, 1),
        100: (2, 0),
        150: (0, 0),
    }
    if e in range(4):
        pos[88] = 2 * e, 0
    if o in range(8):
        pos[112] = 2 * o, 0
    if use126:
        pos[126] = 0, 1
    if a in range(3):
        pos[198] = 0, 1 + 3 * a
    if use270:
        pos[270] = 0, 0
    if k in range(9):
        pos[378] = 0, 1 + 3 * k
    if h in range(2) and t in range(3):
        pos[396] = 2 * h, 1 + 3 * t
    active = [
        m
        for m, (x, y) in pos.items()
        if (2 * q - x) % gcd(m, 16) == 0 and (z + 3 * j - y) % gcd(m, 27) == 0
    ]
    L = sum(1000 // gcd(m, 125) for m in active if m % 5 == 0)
    b = sum(m % 7 == 0 for m in active)
    c = sum(m % 11 == 0 for m in active)
    return L, b, c


@cache
def integral(z, off, L, b, c, caps):
    d, e, f = (Q(x, 1000) for x in caps)
    v = Q(1, 5) / (1 - d)
    r = Q(1, 7) / (1 - e)
    full = max(v, min(Q(1), (1 - Q(L, 1000)) / (1 - d)))
    seven = lambda i: max(Q(), Q(b + i, 7) - e) / (1 - e)
    eleven = lambda i: max(Q(), Q(c + i, 11) - f) / (1 - f)
    U, V = seven(0), eleven(0)
    # Construct the joint zero width. The high/pure calculation alone
    # requires room for a positive-depth cylinder on the 7 axis.
    n = 1 + z
    assert b <= 6 and b + n <= 7 and c + z <= 10
    M = min(full, Q(off, 25) / (1 - d))
    inner = max(Q(), 1 - r - seven(n))
    outer = 1 - r - U
    assert 0 <= inner <= outer and v <= M <= full
    joint = (full - v) * outer - ((full - v) * inner + (M - v) * (outer - inner))

    # Integrate the pair saving on the actual intervals. The length at 7
    # here can reach the entire axis. For two ordered targets the extreme
    # choices are equal removal and maximum removal from the shorter one.
    limit = Q(4, 5) * v
    budget = min(n * limit, max(Q(), d - Q(L, 1000)) / (1 - d))
    if n == 1:
        cases = [(v - budget,)]
    else:
        cases = [
            (v - x, v - budget + x) for x in (budget / 2, max(Q(), budget - limit))
        ]

    def integrate(lengths):
        assert all(v / 5 <= x <= v <= full for x in lengths)
        total = left = Q()
        for right in sorted(set((*lengths, v, full))):
            x = seven(sum(right <= t for t in lengths))
            y = eleven(int(z == 1 and right <= v))
            total += (right - left) * (V * x + U * y - U * V)
            left = right
        return total

    return 1 - full, U, V, joint, min(map(integrate, cases))


def addresses():
    # The third of 126 is zero. When 270 is in region 0 its ninth is zero.
    counts = Counter()
    for r270, e, o, a, h, t, j in product(
        (0, 1, 3, 5), range(4), range(8), range(3), range(2), range(3), range(9)
    ):
        if r270:
            tag = "P"
        elif e % 2:
            tag = f"X{e}"
        elif o % 2:
            tag = f"4{o%4}323"
        else:
            # When 112 is in the half of 28, map its eighth to zero
            # and transport the quarter of 88 by the same permutation.
            quarter = e ^ (o % 4)
            assert quarter in (0, 2)
            if h:
                tag = f"{quarter}0313"
            else:
                swap = lambda x: 3 - x if a == 2 and x else x
                tag = f"{quarter}0{swap(a)}0{swap(t)}"
        counts[tag] += 1
    assert sum(counts.values()) == 20736
    assert len(counts) == 19 and set(counts) == set(check.names)
    return counts


def locations(tag):
    code = check.code_for(tag)
    e, o, a, h, t = code[7:]
    assert code[:7] == (1, 0, 1, 1, 0, 0, 0)
    if tag == "P":
        assert (e, o, a, h, t) == (4, 8, 3, 2, 3)
    elif tag in ("X1", "X3"):
        assert (e, o, a, h, t) == (int(tag[-1]), 8, 3, 2, 3)
    else:
        assert tag == "".join(map(str, code[7:]))

    def eligible(m, r):
        if m in (10, 22, 70):
            return r % 2 == 0
        if m == 28:
            return r % 4 == 0
        if m in (30, 150):
            return r % 6 == 0
        if m == 40:
            return r % 8 == 2
        if m in (42, 66, 126, 198, 210, 330, 336, 378, 462):
            return r % 6 == 4
        if m == 60:
            return r % 12 == 10
        if m == 88:
            return r % 2 == 0 and (e == 4 or r % 8 == 2 * e)
        if m == 100:
            return r % 4 == 2
        if m == 112:
            return r % 2 == 0 and (o == 8 or r % 16 == 2 * o)
        if m == 250:
            return r % 2 == 1
        if m == 270:
            if tag == "P":
                return r % 6 != 0
            return tag.startswith("X") or r % 6 == 0
        if m == 396:
            return r % 6 == 4 and (h == 2 or r % 4 == 2 * h)
        return True

    count = 0
    for m in set(check.core.mixed) | set(check.core.domain("555T")[0][1]):
        for r in range(gcd(m, 144)):
            assert check.allowed(m, r, code, None, "555T") == eligible(m, r)
            count += 1
    for z, q, j, k in product(range(2), range(8), range(9), range(9)):
        expect = direct(z, q, j, e, o, a, h, t, k, o < 8)
        # Within each third a cyclic shift normalizes the last digit of 378.
        if z:
            assert expect == direct(
                z, q, (j - 3 * (k // 3)) % 9, e, o, a, h, t, k % 3, o < 8
            )
        assert check.widths(z, q, j, (e, o, a, h, t, k)) == expect
    return count


@cache
def average(z, level, r, caps, tag, k):
    params = check.code_for(tag)[7:]
    credit = Q()
    for q, j in product(range(r, 8, 2 ** (level - 1)), range(9)):
        L, b, c = direct(z, q, j, *params, k, params[1] < 8)
        value = integral(z, children(z, q), L, b, c, caps)
        if tag in ("P", "X1", "X3"):
            value = (*value[:4], Q())
        assert check.physical(z, q, j, caps, (*params, k)) == value
        credit += value[-1]
    return credit / 432


def measure(tag, cert):
    total = Q()
    weight = tests = cells = active = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        _, z, level, r, d, e, f, order = row
        tests += 1
        weight += v
        if z in (0, 1):
            values = [
                average(z, level, r, (d, e, f), tag, k)
                for k in (range(9) if z else (0,))
            ]
            assert all(x == values[i % 3] for i, x in enumerate(values))
            total += v * min(values)
            cells += len(values) * 9 * (16 >> level)
            active += min(values) > 0
    check.physical.cache_clear()
    return tests, total * 10**15 // weight, cells, active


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


def main():
    names = addresses()
    assert {p.stem for p in here.glob("*.gz")} == set(names)
    columns = [transcript(mode) for mode in ("fast", "signed")]
    assert all(set(table) == set(names) for table in columns)
    records = Counter()
    projections = cells = active = 0
    print("case placements tests active credit")
    for tag in check.names:
        projections += locations(tag)
        cert = json.load(gzip.open(here / (tag + ".gz")))
        records.update(k[0] for k, _ in cert)
        n, credit, physical, positive = measure(tag, cert)
        cells += physical
        active += positive
        for table in columns:
            assert table[tag][:2] == (n, credit)
        print(tag, names[tag], n, positive, credit)
    floors = [min(row[2] for row in table.values()) for table in columns]
    delta = [columns[1][k][2] - columns[0][k][2] for k in names]
    assert 0 <= min(delta) <= max(delta) <= 10
    print(
        "placements",
        sum(names.values()),
        "files",
        len(names),
        "projections",
        projections,
    )
    print("records", sorted(records.items()))
    print("cells", cells, "active tests", active)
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
