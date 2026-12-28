"""Both 108 and 162 occupy wide rows when they are in region 3."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, lcm
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "extend355"))
from confirm import core, verifier, decode, audit
from columns1100.confirm import pure

grid = "33XR"


def retained(cut):
    assert cut == grid
    labels = set(pure) | {108}
    assert {96, 108, 162, 192, 256, 486} <= labels
    return sorted(labels - {96, 108, 162})


@cache
def geometry(cut, z, level, arm):
    assert z in (0, 1, 3, 5) and level in (1, 2, 3)
    assert 0 <= arm < 2 ** (level - 1)
    if z < 2:
        widths = (256 >> level,) * 81
    else:
        assert level == 1
        widths = (48,) * 18 + (16,) * 24 if z == 3 else (40,) * 54
    fees = {}
    for m in retained(cut):
        h = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 243 // gcd(m, 243)])
        exact = Q(h * core.S, lcm(m, 256 * 243))
        fees[m] = -((-exact) // 1)
    return (widths, 5), fees


def files():
    paths = sorted(here.glob("*.gz"))
    counts = Counter()
    for path in paths:
        cut, key, flags = decode(path)
        assert grid == cut
        for args in product("EFS", "LS", "LS"):
            if all(
                p is None or p == a or (p == "L" and a in "EF")
                for p, a in zip(flags, args)
            ):
                counts[key, args] += 1
    assert counts == Counter(
        (key, args)
        for key in verifier.leaves()
        for args in product("EFS", "LS", "LS")
    )
    return paths


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    paths = files()
    verifier.start(*map(Path, sys.argv[1:3]))
    core.geometry, core.retained = geometry, retained
    jobs, gaps = {}, {}
    tests = special = 0
    widths = set()
    for p in paths:
        cut, key, (first, second, third) = decode(p)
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
                widths.add((z, l, u, key[:4], req[1], len(req[0][0]), first == "E"))
        gap = core.check(
            cut, key, cert, jobs, verifier.B,
            keep70=True, boost=True, parity112=first,
            parity352=second, parity448=third, extra44=True,
        )
        assert gap > 0
        gaps[p.stem] = gap
        tests += count
        print(p.stem, count, gap, flush=True)
    print("tests", tests, "special", special, "jobs", len(jobs),
          "minimum", min(gaps, key=gaps.get), min(gaps.values()))
    print("sets of widths", len(widths), "with aligned 112", sum(w[-1] for w in widths))
    for job in sorted(widths):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
