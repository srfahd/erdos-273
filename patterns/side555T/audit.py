"""Enumerate locations and check active labels, omitted prices and rank bounds."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json
import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def placements():
    counts = Counter()
    thirds = list(product((0, 1, 3, 5), range(3)))
    ninths = list(product((0, 1, 3, 5), range(9)))
    for a, b, c, d in product(range(2), range(4), range(2), range(2)):
        shift = next(j for j in range(4) if (a + j) % 2 == 0 and (b + j) % 4 < 2)
        s, h, p = (b + shift) % 4, (c + shift) % 2, (d + shift) % 2
        orientation = f"{s}{h}{p}"
        for equal, small, x, y, r in product(
            range(2), range(2), thirds, thirds, ninths
        ):
            tag = ("Q" if equal else "T" if orientation == "111" else "S") + orientation
            if tag in ("Q111", "S110", "T111"):
                if small:
                    tag += "A"
                elif x[0] != 1:
                    tag += "B"
                elif tag != "S110":
                    tag += "F"
                elif y[0] != 1:
                    tag += "C"
                else:
                    # Normalize thirds in region 1 and the ninth in region 0 independently.
                    perm = list(dict.fromkeys([x[1], y[1], 0, 1, 2]))
                    assert perm.index(x[1]) == 0 and perm.index(y[1]) == int(
                        x[1] != y[1]
                    )
                    if r[0] == 0:
                        assert [(i - r[1]) % 9 for i in range(9)].index(0) == r[1]
                    tag += ("D" if x[1] == y[1] else "E") + ("0" if r[0] == 0 else "7")
            counts[tag] += 1
    assert sum(counts.values()) == 663552
    assert set(counts) == {p.stem for p in check.here.glob("*.gz")}
    assert len(counts) == 26
    return counts


def addresses(code):
    s, h, p, branch, collision, r270 = code[7:]
    binary = {
        10: (2, 0),
        22: (2, 0),
        28: (4, 0),
        40: (8, 2 * s),
        60: (4, 2 * h),
        70: (2, 0),
        88: (2, 0),
        100: (4, 2 * p),
    }
    if branch:
        binary[250] = 2, int(branch == 1)
    ternary = {30: {0}, 42: {4}, 60: {4}, 66: {4}, 150: {0}, 210: {4}}
    outside = {1, 2, 3, 4, 5}
    if branch >= 2:
        ternary[126] = {4} if branch >= 3 else {0, 1, 2, 3, 5}
    if branch in (3, 4, 5):
        ternary[198] = {4} if branch != 3 else {0, 1, 2, 3, 5}
    if r270 != 9:
        ternary[270] = {0} if not r270 else outside
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    for m in labels:
        g = gcd(m, 144)
        step, start = binary.get(m, (1, 0))
        expected = {
            x % g for x in range(start, 144, step) if x % 6 in ternary.get(m, range(6))
        }
        actual = {x for x in range(g) if check.allowed(m, x, code, None, "555T")}
        assert actual == expected and actual, (m, code, actual, expected)
    return len(labels)


@cache
def outside(z, q, s, h, collision):
    possible = set()
    # Digits of 10 and G are 0 and 1. The other three labels can repeat.
    for a30, a40, a60 in product(
        (2, 3, 4), (1,) if collision else (2, 3, 4), (2, 3, 4)
    ):
        blocked = {0, 1}
        if z == 0:
            blocked.add(a30)
        if q % 4 == s:
            blocked.add(a40)
        if z == 1 and q % 2 == h:
            blocked.add(a60)
        possible.add(5 - len(blocked))
    return max(possible)


@cache
def widths(z, q, j, params):
    s, h, p, b, collision, r270 = params
    # Residues on the binary and ternary projections before compression.
    positions = {
        10: (0, 0),
        22: (0, 0),
        28: (0, 0),
        30: (0, 0),
        40: (2 * s, 0),
        42: (0, 1),
        60: (2 * h, 1),
        66: (0, 1),
        100: (2 * p, 0),
        150: (0, 0),
    }
    if b >= 2:
        positions[250] = 0, 0
    if b >= 3:
        positions[126] = 0, 1
    if b in (4, 5):
        positions[198] = 0, 1 + 3 * (b - 4)
    if r270 == 0:
        positions[270] = 0, 0
    active = [
        m
        for m, (x, y) in positions.items()
        if (2 * q - x) % gcd(m, 16) == 0 and (z + 3 * j - y) % gcd(m, 27) == 0
    ]
    return [
        sum((Q(1, gcd(m, t**3)) for m in active if m % t == 0), Q()) for t in (5, 7, 11)
    ]


@cache
def cells(z, q, j, caps, params):
    s, h, p, b, collision, r270 = params
    gamma = [Q(1000, 1000 - a) for a in caps]
    v, w, r = [a / b for a, b in zip(gamma, (5, 7, 11))]
    a5, a7, a11 = widths(z, q, j, params)
    U, V, W = [
        max(t, min(1, g * (1 - b))) for t, g, b in zip((v, w, r), gamma, (a5, a7, a11))
    ]
    # No condition on G from either target is needed on a colliding quarter.
    count = 0 if collision and q % 4 == s else 1 + z
    Vp = min(1, gamma[1] * (1 - a7 - Q(count, 7)))
    T = min(U, outside(z, q, s, h, collision) * v)
    assert w <= Vp <= V and v <= T <= U <= 1
    joint = (U - v) * (V - w) - ((U - v) * (Vp - w) + (T - v) * (V - Vp))
    assert check.physical(z, q, j, caps, params) == (1 - U, 1 - V, 1 - W, joint, Q())
    return True


def run():
    counts = placements()
    names = check.collision + check.other + check.trials
    assert set(names) == set(counts) and len(names) == 26
    print("placements", sum(counts.values()), sorted(counts.items()))
    tests = {}
    records = {t: Counter() for t in "QST"}
    total = Counter()
    for tag in names:
        b = {"": 0, "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6}[tag[4:5]]
        params = (*map(int, tag[1:4]), b, int(tag[0] == "Q"), int(tag[5:] or 9))
        code = (1, 0, 1, 1, 0, 0, 0, *params)
        total["labels"] += addresses(code)
        cert = json.load(gzip.open(check.here / (tag + ".gz")))
        row = Counter(k[0] for k, v in cert)
        tests[tag] = row["p"]
        records[tag[0]].update(row)
        for k, v in cert:
            if k[0] != "p":
                continue
            _, z, l, u, d, e, f, order = k
            req, omit = check.key(k, code, "555T")
            assert req[1] == 0
            qs = list(range(u, 8, 2 ** (l - 1)))
            expected = tag[0] == "Q" and z < 2 and all(q % 4 == params[0] for q in qs)
            assert omit == expected
            if omit:
                total[f"omitted R{z}"] += 1
            if z >= 3:
                continue
            for q, j in product(qs, range(9)):
                assert cells(z, q, j, (d, e, f), params)
                total["cells"] += 1
    print("checks", sorted(total.items()))
    for t, rec in records.items():
        print(
            t, sum(v for k, v in counts.items() if k.startswith(t)), sorted(rec.items())
        )
    values = {}
    for mode in ("fast", "signed"):
        header, *rows = (check.here / (mode + ".txt")).read_text().splitlines()
        assert header == "case tests margin"
        lines = [s.split() for s in rows]
        assert [k for k, n, m in lines] == names
        assert all(
            tests[k] == int(n) and (int(m) < 0 if k.startswith("T") else int(m) > 0)
            for k, n, m in lines
        )
        values[mode] = {k: int(m) for k, n, m in lines}
        for t in "QS":
            print(mode, t, min((int(m), k) for k, n, m in lines if k.startswith(t)))
        print(mode, "trials", [(k, int(m)) for k, n, m in lines if k.startswith("T")])
    diff = [values["signed"][k] - values["fast"][k] for k in names]
    assert 0 <= min(diff) <= max(diff) <= 10
    print("difference", min(diff), max(diff))
    print("PASS")


if __name__ == "__main__":
    check.n.physical = check.physical
    check.core.factors = check.u.factors
    check.core.allowed = check.allowed
    run()
