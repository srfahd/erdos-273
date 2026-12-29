"""Audit compulsory prefixes and the dimensions of the rank-one strips."""

from collections import Counter
from fractions import Fraction as Q
import gzip
import json
from math import gcd
import check

if not __debug__:
    raise RuntimeError("Enable assertions")

check.n.physical = check.prev.physical
check.core.factors = lambda *args: check.prev.terms(*args)[:3]
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1)
raw = {10: (0, 0), 30: (0, 0), 40: (2, 0), 60: (2, 1), 100: (2, 0), 150: (0, 0)}
with gzip.open(check.here / "GT-A.gz") as stream:
    cert = json.load(stream)
counts = Counter(k[0] for k, v in cert)
print("records", sorted(counts.items()))
levels = Counter()
prefixes = Counter()
for key, v in cert:
    if key[0] != "p":
        continue
    (shape, caps, order, H), use = check.key(key, code, "555T")
    if not use:
        continue
    _, z, level, r, d, e, f, _ = key
    assert z in (0, 1) and use == level
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == r]
    expected = {
        m
        for m, (x, y) in raw.items()
        if (z - y) % gcd(m, 3) == 0 and all((2 * q - x) % gcd(m, 8) == 0 for q in qs)
    }
    assert expected == set(order[: len(expected)])
    assert sum(1000 // gcd(m, 25) for m in expected) >= d
    prefixes[tuple(order[: len(expected)])] += 1
    levels[z, level] += 1
    hist = check.sieve.histogram(shape, check.sieve.A, check.sieve.J)
    active = total = 0
    for (a, b), (size, _) in hist.items():
        if not size:
            continue
        assert all(
            m % (2 ** (a + 1)) and m % (3 ** (b + 1)) for m in expected | {70, 210}
        )
        total += size
        if level > 1 or a == 1:
            active += size
    assert Q(active, total) == Q(sum(q % 2 for q in qs), len(qs))
    v5 = Q(200, 1000 - d)
    assert Q(40, 1000 - d) == v5 - Q(160, 1000 - d)
    assert v5 / 5 <= Q(160, 1000 - d) <= v5 <= 1
print("regions and levels", sorted(levels.items()))
print("prefixes", sorted(prefixes.items()))
for mode in ("fast", "signed"):
    report, verdict = (check.here / (mode + ".txt")).read_text().splitlines()
    assert verdict == "PASS"
    assert report.split()[:-1] == [
        "tests",
        str(counts["p"]),
        "refined",
        str(sum(levels.values())),
        "margin",
    ]
    margin = int(report.split()[-1])
    assert margin > 0
    print(mode, margin)
print("PASS")
