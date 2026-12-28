"""Replay the old 155 tests with the overlap correction and the four joint addresses."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
import json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "by112"))
import check as verifier

core = verifier.core


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    target = "355T"
    key = "1110Y"
    path = here / "failed" / "355T-1110Y-LSL.json"
    cert = json.loads(path.read_text())
    jobs = {}
    prices = Counter()
    weight = tests = 0
    delta = Q()
    labels = (240, 420, 88, 352)
    assert all(m in core.mixed and m not in core.retained(target) for m in labels)
    for k, v in cert:
        if k[0] != "p":
            continue
        tests += 1
        weight += v
        z, l, u = k[1:4]
        req = core.request(target, k, key)
        if req not in jobs:
            jobs[req] = core.compute_price(req)
        for m in labels:
            prices[(z, l, u), m] += v * jobs[req].get(m, 0)
        if z == 0 and (l, u) in ((1, 0), (2, 1)):
            assert len(req[0][0][0]) == 81
            delta += Q(22 * 1000 * v, 6 * 72 * 125 * (1000 - k[4]))
    assert tests == 155 and delta > 0
    args = dict(keep70=True, boost=True, parity112="L", parity352="S", parity448="L")
    try:
        core.check(target, key, cert, jobs, verifier.B, **args)
    except AssertionError as error:
        ((name, gap),) = error.args
        assert name == key and gap < 0
    else:
        raise RuntimeError("The original test should fail")
    scale = Q(10**15, weight)
    new = core.check(target, key, cert, jobs, verifier.B, extra44=True, **args)
    assert new == int((gap + delta) * scale) and new > 0

    # Physical occurrences are summed before imposing the common address.
    def charges(m):
        t = gcd(24, m)
        return [sum(prices[pos, m] for pos in core.positions(t, r)) for r in range(t)]

    a, b, c, d = map(charges, labels)
    assert list(map(len, (a, b, c, d))) == [24, 12, 8, 8]
    joint = Counter()
    for r, s in product(range(2, 88, 4), range(2, 352, 4)):
        if s % 16 == 2 or s % 88 == r:
            continue
        joint[(c[(r + 1) % 8] + d[(s + 1) % 8])] += 1
    assert sum(joint.values()) == 1386
    naive = max(a) + max(b) + max(c[1::2]) + max(d[1::2])
    lower = Counter()
    for i, j in product(range(24), range(12)):
        for pair, n in joint.items():
            save = Q(naive - a[i] - b[j] - pair, core.S)
            assert save >= 0
            lower[save] += n
    assert sum(lower.values()) == 24 * 12 * 1386
    print("tests", tests, "original", gap * scale // 1, "improved", new)
    print("88 and 352 pairs", sum(joint.values()), "distinct joint charges", len(joint))
    print("four-address combinations", sum(lower.values()))
    print("positive before correction", sum(n for v, n in lower.items() if gap + v > 0))
    print(
        "positive after correction",
        sum(n for v, n in lower.items() if gap + v + delta > 0),
    )
    print("minimum", (gap + delta + min(lower)) * scale // 1)
    assert gap + delta + min(lower) > 0
    print("PASS")


if __name__ == "__main__":
    run()
