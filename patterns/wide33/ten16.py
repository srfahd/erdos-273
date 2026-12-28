"""Either 96 or 192 in region 3 must use 10 modulo 16."""

from fractions import Fraction as Q
from functools import cache
from math import gcd, lcm
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "extend355"))
from confirm import core, verifier, decode, audit
from columns1100.confirm import pure

profiles = {
    # Removed labels, widths in region 3, widths in region 5.
    "55XR": ({96, 108, 162}, (40,) * 27 + (16,) * 27, (48,) * 42),
    "55XC": ({96, 108, 162, 192}, (36,) * 27 + (8,) * 27, (48,) * 42),
    "333C": ({96, 108, 162, 192, 486}, (44,) * 14 + (16,) * 27, (40,) * 54),
}


def retained(cut):
    labels = set(pure) | {108}
    assert {96, 108, 162, 192, 256, 486} <= labels
    return sorted(labels - profiles[cut][0])


@cache
def geometry(cut, z, level, arm):
    assert z in (0, 1, 3, 5) and level in (1, 2, 3)
    assert 0 <= arm < 2 ** (level - 1)
    if z < 2:
        widths = (256 >> level,) * 81
    else:
        assert level == 1
        widths = profiles[cut][1 if z == 3 else 2]
    fees = {}
    for m in retained(cut):
        h = sum(min(w, 256 // gcd(m, 256)) for w in widths[: 243 // gcd(m, 243)])
        exact = Q(h * core.S, lcm(m, 256 * 243))
        fees[m] = -((-exact) // 1)
    return (widths, 5), fees


def files():
    paths = sorted((here / "ten16").glob("*.gz"))
    assert {p.stem for p in paths} == {
        f"{grid}-{key}-A" for grid in profiles for key in verifier.leaves()
    }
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
        assert first is second is third is None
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
