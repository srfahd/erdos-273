"""Reconstruct the physical widths before the binary normalization."""

from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import gcd
import gzip
import json
import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def physical(a, b, c, d, z, q, omit, caps):
    targets = {
        10: (0, 0),
        22: (0, 0),
        28: (a, 0),
        30: (0, 0),
        42: (0, 1),
        60: (c, 1),
        66: (0, 1),
        100: (d, 0),
        150: (0, 0),
    }
    if z != omit:
        targets[40] = (b, 0)
    active = [
        m
        for m, (x, y) in targets.items()
        if (2 * q - 2 * x) % gcd(m, 16) == 0 and (z - y) % gcd(m, 3) == 0
    ]
    values = []
    for prime, cap in zip((5, 7, 11), caps):
        width = sum((Q(1, gcd(prime**2, m)) for m in active if m % prime == 0), Q())
        left = min(1, (1 - width) * Q(1000, 1000 - cap))
        values.append(1 - left)
    return (*values, Q(), Q())


if __name__ == "__main__":
    files = {}
    counts = Counter()
    for i in range(2):
        with gzip.open(check.here / (str(i) + ".gz")) as stream:
            cert = json.load(stream)
        counts.update(k[0] for k, v in cert)
        files[i] = [k for k, v in cert if k[0] == "p"]
    seen = Counter()
    cells = 0
    check.n.physical = check.physical
    check.core.factors = check.u.factors
    for a, b, c, d, i in product(range(2), range(4), range(2), range(2), range(2)):
        shift = next(t for t in range(4) if (a + t) % 2 == 0 and (b + t) % 4 < 2)
        params = ((b + shift) % 4, (c + shift) % 2, (d + shift) % 2, i)
        tag = "".join(map(str, params))
        seen[tag] += 1
        for key in files[i]:
            _, z, level, r, *tail = key
            assert (level, r) == (1, 0)
            code = (1, 0, 1, 1, 0, 0, 0, *params)
            assert check.key(key, code, "555T")[1] == (i == z)
            if z >= 3:
                continue
            caps = tuple(tail[:3])
            for q in range(8):
                direct = physical(a, b, c, d, z, q, i, caps)
                for j in range(9):
                    assert check.physical(z, (q + shift) % 8, j, caps, params) == direct
                    cells += 1
    assert seen == Counter({tag: 4 for tag in check.names})
    print(
        "orientations and omissions",
        sum(seen.values()),
        "normalized",
        len(seen),
        "cells",
        cells,
    )
    print("records", sorted(counts.items()))
    for mode in ("fast", "signed"):
        header, *rows = (check.here / (mode + ".txt")).read_text().splitlines()
        assert header == "case tests margin"
        entries = [r.split() for r in rows]
        assert [tag for tag, t, m in entries] == check.names
        assert all(
            len(files[int(tag[-1])]) == int(t) and int(m) > 0 for tag, t, m in entries
        )
        print(
            mode,
            sum(int(t) for tag, t, m in entries),
            min(int(m) for tag, t, m in entries),
        )
    print("PASS")
