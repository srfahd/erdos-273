"""Reprice the 24 signed comparisons of 333T-ESL using the physical union at 5."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import lcm
from pathlib import Path
import gzip, json

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent


def cylinder(r, m):
    return sum(1 << x for x in range(r, 125, m))


whole = tuple(cylinder(i, 5) for i in range(5))
child100, child150 = cylinder(4, 25), cylinder(9, 25)
leaves = tuple(1 << i for i in range(125))


@cache
def rates(code, r):
    # Units of one thousandth on one entire quarter in one ternary ninth.
    v = [Q() for i in range(4)]
    half = Q()
    weight = 0
    name = f"333T-ESL-{code}-{r}.gz"
    for row, w in json.load(gzip.open(here / name)):
        if row[0] != "p":
            continue
        weight += w
        z, l, u, i = row[1:5]
        if z:
            continue
        assert 1 <= l <= 3 and 0 <= u < 2 ** (l - 1) and 0 <= i <= 800
        if l < 3 and 1 % (2 ** (l - 1)) == u:
            half += Q(9 * w, 24 * 81 * (1000 - i))
        for q in range(4):
            if q % (2 ** (l - 1)) == u:
                v[q] += Q(9 * w, 24 * 81 * (1000 - i))
    old1 = v[1] * (112 - 8 * (r == 0))
    old3 = v[3] * 80 + 8 * half
    assert weight > 0 and half <= min(v[1], v[3])
    old = min(old1, old3) + v[1] * (88 + 8 * (r == 0))
    denom = lcm(*(x.denominator for x in v + [old]))
    return tuple(int(x * denom) for x in v), int(old * denom), weight * denom


@cache
def profile(code, e, digit180, digit270):
    # Fixed whole digits of 10 and 30 and the child of 150.
    fixed = whole[0] | whole[1] | child150
    assert (digit180 == -1) == (code == "110")
    t = int(code[-1])
    rows = Counter()
    for q, y in product(range(4), range(9)):
        union = fixed
        size = 448 + 8 * e
        if q % 2:
            union |= whole[2] | child100
            size += 240
        if q == 1:
            union |= whole[3]
            size += 200
        if y == 0:
            union |= whole[digit270]
            size += 200
        if digit180 != -1 and q % 2 == 0 and y % 3 == t:
            union |= whole[digit180]
            size += 200
        if size > 800:
            rows[q, size, union] += 1
    return tuple((q, size, union, count) for (q, size, union), count in rows.items())


def credit(parts, a, b):
    occupied = leaves[a]
    if b >= 0:
        occupied |= leaves[b]
    amounts = [0] * 4
    for q, size, mask, count in parts:
        overlap = size - 8 * (mask | occupied).bit_count()
        assert overlap >= 0
        amounts[q] += count * min(overlap, size - 800)
    return amounts


def free(x):
    return x >= 0 and x % 5 == 4 and x % 25 not in (4, 9)


def run():
    old = {}
    replay = (here / "replay.txt").read_text().splitlines()
    assert replay[-1] == "PASS"
    for line in replay:
        if line.startswith("333T ESL "):
            g, flag, code, r, j, t, d, m = line.split()
            tag = (code, int(r), int(j))
            assert int(m) < 0 and tag not in old
            old[tag] = int(m)
    assert len(old) == 24
    print(
        "code 750 digit270 assignments positive negative least_positive largest_negative"
    )
    wins, losses = [], []
    cases = 0
    for code, r in product(("000", "001", "110"), (0, 1)):
        v, c, w = rates(code, r)
        margins = [old[code, r, h] for h in (0, 2, 4, 6)]
        for d in (3, 4):
            good, bad = [], []
            for d2 in ((-1,) if code == "110" else (3, 4)):
                parts = profile(code, r == 0, d2, d)
                for a, b in product(range(125), range(125) if r == 0 else (-1,)):
                    cases += 1
                    u = credit(parts, a, b)
                    delta = sum(v[i] * x for i, x in enumerate(u)) - c
                    assert delta >= 0
                    gain = delta * 10**15 // w
                    remains = (
                        code != "000"
                        and (free(a) or free(b))
                        and not (code == "110" and r == 1 and d == 3)
                    )
                    for m in margins:
                        if remains:
                            assert m + gain < 0
                            bad.append(m + gain)
                        else:
                            assert m + gain > 0
                            good.append(m + gain)
            wins.extend(good)
            losses.extend(bad)
            print(
                code,
                r,
                "C" if d == 3 else "D",
                len(good) + len(bad),
                len(good),
                len(bad),
                min(good),
                max(bad) if bad else "-",
            )
    assert cases == 157500 and len(wins) + len(losses) == 4 * cases
    print("profiles", cases, "comparisons", 4 * cases)
    print("positive", len(wins), "minimum", min(wins))
    print("negative", len(losses), "maximum", max(losses))
    print("PASS")


if __name__ == "__main__":
    run()
