"""Reprice 333T-ESL with 750 in region 0 using the exact union on 125 points."""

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

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from next180Y.verify import core, verifier, key, Placement, fees, shapes
from next180Y.transfer import (
    here as prior,
    rates,
    cylinder,
    whole,
    child100,
    child150,
    free,
)

# Leave 10,30,G,C,D at 0,1,2,3,4 as in the previous computation.
digits = (3, 4)
F = (14, 19, 24)
leaves = ((14, 39, 60), (14, 19, 150), (14, 3, 750), (14, 0, 2550))
children = (
    tuple((a, 1) for a in range(3, 25, 5)) + tuple((a, 1) for a in F) + ((0, 17),)
)
skipped = ((0, 25),)
columns = ("00", "01", "02", "03", "10", "11", "12", "13")
codes = ("001", "110")
octants = (0, 2, 4, 6)


def threshold(code, digit, j, h, col):
    # Rows indexed by even quarters together, quarter 1 and quarter 3.
    table = {
        "001": (
            (68, 68, 68, 68, 55, 68, 55, 68),
            (73, 73, 73, 73, 62, 73, 62, 73),
            (73, 73, 73, 73, 62, 73, 62 + int(j != 0), 73),
        ),
        "110": (
            (64, 64, 64, 64, 55, 64, 55, 64),
            (
                68,
                65,
                68,
                68 + int(digit == 3),
                59,
                61 + 6 * int(j != 0),
                59,
                67 + int(j != 0),
            ),
            (70, 65, 70, 70, 55, 67, 55, 67),
        ),
    }
    return table[code][0 if h % 2 == 0 else (h + 1) // 2][columns.index(col)]


def address_savings(code):
    # Only the ordinary charges of 400 and 600 need to be reconstructed.
    branch = Placement(-1, int(code[0]), int(code[1]), int(code[2]), -1, -1, 0)
    cert = json.load(gzip.open(prior / f"333T-ESL-{code}-0.gz"))
    costs = Counter()
    weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request("333T", row, key, physical=branch)
        pos = tuple(row[1:4])
        prices = fees(pair, *pos, "F")
        weight += v
        for m in (400, 600):
            assert m in core.mixed
            costs[pos, m] += v * prices[m]
    assert weight > 0

    def totals(m, d):
        return [sum(costs[p, m] for p in core.positions(d, a)) for a in range(d)]

    x = totals(400, 8)
    y = totals(600, 24)
    savings = {}
    for h, col in product(range(4), columns):
        z, q = map(int, col)
        (a,) = [r for r in range(24) if r % 3 == z and r % 8 == 2 * q]
        delta = max(x) - x[2 * h] + max(y) - y[a]
        assert delta >= 0
        savings[h, col] = delta * 10**15 // (core.S * weight)
    return savings


@cache
def union_credit(digit, h, k, a, b, x, y):
    # Use two eighths in each odd quarter. If 400 is present put it
    # in the first of the two, since all other labels use both or neither.
    result = []
    for q in (1, 3):
        value = 0
        for half in (0, 1):
            parts = [whole[0], whole[1], whole[2], child100, child150, 1 << a, 1 << b]
            if q == 1:
                parts.append(whole[3])
            if h == q and half == 0:
                parts.append(cylinder(x, 25))
            if k == q:
                parts.append(cylinder(y, 25))
            for marked, amount in ((False, 8), (True, 1)):
                components = parts + ([whole[digit]] if marked else [])
                occupied = nominal = 0
                for piece in components:
                    occupied |= piece
                    nominal += piece.bit_count()
                available = max(0, nominal - 100)
                overlap = nominal - occupied.bit_count()
                if q == 3 and not marked:
                    assert available == 0
                else:
                    assert overlap <= available
                value += amount * min(available, overlap)
        result.append(value)
    return tuple(result)


@cache
def profiles(digit, h, k):
    blocks = Counter()
    for (a, b, count), (x, i), (y, t) in product(
        leaves, children if h > 0 else skipped, children if k > 0 else skipped
    ):
        assert (free(a) or free(b)) and a != b
        p, q = union_credit(digit, h, k, a, b, x, y)
        blocks[p, q] += count * i * t
    assert sum(blocks.values()) == 3510 * 25**2
    return blocks


def consequences(code, digit, j, h, col):
    # Check the implications stated in the note, before grouping by overlap.
    t = h if h % 2 else -1
    k = int(col[1]) if col in ("01", "03") else -1
    limit = threshold(code, digit, j, h, col)
    for (a, b, _), (x, _), (y, _) in product(
        leaves, children if t > 0 else skipped, children if k > 0 else skipped
    ):
        if sum(union_credit(digit, t, k, a, b, x, y)) > limit:
            continue
        both = free(a) and free(b)
        projected = {a % 25, b % 25}
        if t == 1:
            assert x in F
        if k == 1:
            assert y in F
            if t == 1:
                assert x != y
            if code == "110" or digit == 4:
                assert y not in projected
            if code == "110":
                assert both
                if t == 1 and digit == 4:
                    assert len(projected) == 1 and projected | {x, y} == set(F)
        if digit == 3 and not both:
            assert t in (1, 3) and x in F
            if k in (1, 3):
                assert y in F
            if code == "110":
                assert t == 3 and col in ("00", "02", "03")
                assert x not in projected
                if k == 3:
                    assert y not in projected and y != x
        if digit == 4 and not both and k == 3 and code == "110":
            assert y % 5 == 3


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    assert key == "1110Y"
    shapes("333T")
    signed = {}
    lines = (prior / "replay.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    for line in lines:
        if line.startswith("333T ESL "):
            grid, flags, code, r, j, t, d, m = line.split()
            if code in codes and int(r) == 0:
                assert (code, int(j)) not in signed and int(m) < 0
                signed[code, int(j)] = int(m)
    assert len(signed) == 8
    distinct = set()
    counts = Counter()
    low, high = 10**30, -(10**30)
    for code in codes:
        savings = address_savings(code)
        v, old, den = rates(code, 0)
        wins = losses = checks = 0
        for h, col, digit in product(range(4), columns, digits):
            z, q = map(int, col)
            x = h if h % 2 else -1
            y = q if not z and q % 2 else -1
            for j in octants:
                consequences(code, digit, j, h, col)
            for (p, s), n in sorted(profiles(digit, x, y).items()):
                distinct.add((p, s))
                # One point on one eighth accounts for four thousandths
                # of the 5-axis in the corresponding quarter.
                delta = 4 * (p * v[1] + s * v[3]) - old
                assert delta >= 0
                change = delta * 10**15 // den
                for j in octants:
                    m = signed[code, j] + change + savings[h, col]
                    checks += 1
                    if p + s <= threshold(code, digit, j, h, col):
                        assert m < 0, (code, digit, h, col, j, p, s, m)
                        losses += n
                        high = max(high, m)
                    else:
                        assert m > 0, (code, digit, h, col, j, p, s, m)
                        wins += n
                        low = min(low, m)
        print(code, "checks", checks, "positive", wins, "negative", losses)
        counts.update(checks=checks, positive=wins, negative=losses)
    assert counts["positive"] + counts["negative"] == 2 * 4 * 8 * 2 * 4 * 3510 * 25**2
    print("profiles", len(distinct), "checks", counts["checks"])
    print("positive", counts["positive"], "minimum", low)
    print("negative", counts["negative"], "maximum", high)
    print("PASS")


if __name__ == "__main__":
    run()
