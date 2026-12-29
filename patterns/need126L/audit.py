"""Enumerate the positions in NG-A and check the destination sets and dimensions."""

from collections import Counter
from itertools import product
from math import gcd
from fractions import Fraction as Q
import gzip
import json
import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def covers():
    targets = check.targets
    assert set(targets) == {126, 198, 112, 330, 336, 378, 396, 462}
    assert targets[:2] == (126, 198)
    counts = Counter()
    for values in product(*[(0, 3) if m == 112 else (0, 1, 3, 5) for m in targets]):
        bad = [m for m, z in zip(targets, values) if z != (0 if m == 112 else 1)]
        if bad:
            counts[bad[0]] += 1
        else:
            counts[0] += 1
    assert counts[0] == 1 and sum(counts.values()) == 32768
    print("first failure, 0 for none", sorted(counts.items()))


def projections(target, code):
    axes = {
        10: (2, 0),
        22: (2, 0),
        28: (4, 0),
        40: (8, 2),
        60: (4, 2),
        70: (2, 0),
        88: (2, 0),
        100: (4, 2),
        250: (2, 1),
    }
    by6 = {30: {0}, 42: {4}, 60: {4}, 66: {4}, 150: {0}, 210: {4}}
    if target != 126:
        by6[126] = {4}
    if target not in (126, 198):
        by6[198] = {4}
    if target == 112:
        axes[112] = 2, 1
    else:
        by6[target] = {0, 1, 2, 3, 5}
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    for m in labels:
        g = gcd(m, 144)
        step, start = axes.get(m, (1, 0))
        expect = {
            i % g for i in range(start, 144, step) if i % 6 in by6.get(m, range(6))
        }
        actual = {r for r in range(g) if check.allowed(m, r, code, target, "555T")}
        assert actual == expect and actual
    return len(labels)


def direct(z, q, j, caps, target):
    # Reuse the already audited bounds without 126, then add its marked third.
    H, U, V, J, _ = check.prev.physical(z, q, j, caps, check.base[7:])
    if z == 0 or j % 3 or target == 126:
        return H, U, V, J, Q()
    d, e, f = caps
    ga, gb = Q(1000, 1000 - d), Q(1000, 1000 - e)
    # Here 42 and 126 each take one digit at seven, and 28 does in its half.
    b = 2 + (q % 2 == 0)
    width = min(Q(1), gb * (1 - Q(b, 7)))
    tight = min(Q(1), gb * (1 - Q(b + 2, 7)))
    outside = ga * Q((15, 5, 15, 9)[q % 4], 25)
    return H, 1 - width, V, (width - tight) * max(Q(), 1 - H - outside), Q()


def audit():
    covers()
    records = Counter()
    tests = {}
    for target in check.targets:
        code = (*check.base, target != 126)
        records["labels"] += projections(target, code)
        cert = json.load(gzip.open(check.here / f"{target}.gz"))
        records.update(k[0] for k, v in cert)
        tests[target] = sum(k[0] == "p" for k, v in cert)
        for k, v in cert:
            if k[0] != "p" or k[1] >= 2:
                continue
            _, z, l, r, d, e, f, order = k
            caps = (d, e, f)
            for q, j in product(range(r, 8, 2 ** (l - 1)), range(9)):
                assert check.physical(z, q, j, caps, target != 126) == direct(
                    z, q, j, caps, target
                )
                records["cells"] += 1
    print("checks", sorted(records.items()))
    for mode in ("fast", "signed"):
        header, *body = (check.here / (mode + ".txt")).read_text().splitlines()
        assert header == "target tests margin"
        rows = [tuple(map(int, line.split())) for line in body]
        assert [m for m, n, t in rows] == list(tests)
        assert all(tests[m] == n and t > 0 for m, n, t in rows)
        print(mode, min((t, m) for m, n, t in rows))
    print("PASS")


if __name__ == "__main__":
    audit()
