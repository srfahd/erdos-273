"""Refine the surviving T cells by three small-region width tests."""

from functools import cache
from pathlib import Path
from math import gcd, lcm
from fractions import Fraction as Q
import sys, gzip, json
from confirm import core, verifier, decode, audit

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
ordinary = core.geometry
mode = sys.argv[3]
assert mode in ("K", "M", "W")


@cache
def geometry(cut, z, l, u):
    original = ordinary(cut, z, l, u)
    if z != (5 if mode == "M" else 3):
        return original
    assert cut in ("313T", "353T") and (l, u) == (1, 0)
    (w, j), fees = original
    assert j == 5 and 256 not in fees
    if mode == "M":
        assert w == (35,) * (54 - 3 * (cut == "353T"))
        kept = (36,) * len(w)
    else:
        assert w == (47,) * 17 + (15,) * 27
        kept = (47,) * 17 + (16,) * 27 if mode == "K" else (47,) * 18 + (15,) * 26
    assert len(kept) == len(w) and all(a >= b for a, b in zip(kept, w))
    new = {}
    for m in fees:
        n = sum(min(s, 256 // gcd(m, 256)) for s in kept[: 243 // gcd(m, 243)])
        exact = Q(n * core.S, lcm(m, 256 * 243))
        new[m] = -((-exact) // 1)
        assert new[m] >= fees[m]
    return (kept, j), new


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired"}
    paths = sorted((here / mode).glob("*.gz"))
    assert [p.stem for p in paths] == ["313T-1010Y-E", "313T-1111-E", "353T-1010Y-E"]
    verifier.start(*map(Path, sys.argv[1:3]))
    core.geometry = geometry
    widths = set()
    tests = special = 0
    for p in paths:
        cut, key, flags = decode(p)
        assert flags == ("E", None, None)
        jobs = {}
        cert = json.load(gzip.open(p))
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            count += 1
            req, flag = core.request(cut, row, key)
            special += flag
            if (req, flag) not in jobs:
                jobs[req, flag] = core.compute_price((req, flag))
            z, l, u = row[1:4]
            if z < 2:
                widths.add((z, l, u, key[:4], req[1], len(req[0][0]), True))
        gap = core.check(
            cut, key, cert, jobs, verifier.B, keep70=True, boost=True, parity112="E"
        )
        print(p.stem, count, gap, flush=True)
        assert gap > 0
        tests += count
    print("tests", tests, "special", special, "sets of widths", len(widths))
    for job in sorted(widths):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
