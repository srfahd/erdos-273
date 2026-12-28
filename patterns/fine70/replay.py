"""Price the four alternatives for 70 on two residual grids."""

from functools import cache
from math import lcm
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "extend355"))
from confirm import core, verifier, decode, audit, shapes
from trim162.confirm import A, J, mixed, histogram, experiment
from row270.sieve import strips


def files(branch, vertical=False):
    if vertical:
        paths = sorted((here / "W" / branch).glob("*.gz"))
        assert {p.stem for p in paths} == {
            f"{g}-1010Y-ES{q}" for g in ("333W", "555W") for q in "LS"
        }
        return paths
    paths = sorted((here / branch).glob("*.gz"))
    assert {p.stem for p in paths} == {
        f"{grid}-1010Y-E{p}{q}"
        for grid in ("313T", "353T")
        for p in ("S" if grid == "313T" else "LS")
        for q in "LS"
    }
    return paths


def independent(req, labels):
    shape, caps, order, bands = req
    den = lcm(*(x.denominator for line in bands for x in line))
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in labels.items() if t[0] <= a and t[1] <= b}
        events.append((n * den, active))
    # The rank-zero correction excludes 70 in either kernel.
    for b, a, n, active in strips(shape):
        assert 70 not in active
        if bands[b][a]:
            events.append((-n * int(bands[b][a] * den), active))
    gross = experiment(caps, 5, 0)(order, events)
    assert all(v >= 0 for v in gross.values())
    return {m: -((-v) // den) for m, v in gross.items()}


@cache
def virtual(req, branch):
    shape, caps, order, bands = req
    assert len(shape[0]) in (80, 81) and len(set(shape[0])) == 1
    assert mixed[70] == (1, 0, 1, 1, 0)
    assert branch in ("G270", "G150")
    replacement = (1, 2, 1, 1, 0) if branch == "G270" else (1, 0, 2, 1, 0)
    labels = {**mixed, 70: replacement}
    if "--fast" not in sys.argv:
        return independent(req, labels)
    from all270 import signed

    # Only the input array of this single kernel call uses the altered depths.
    original = signed.mixed
    assert original == mixed
    try:
        signed.mixed = labels
        prices = signed.task(req)
    finally:
        signed.mixed = original
    if "--cross" in sys.argv:
        assert prices == independent(req, labels)
    return prices


def corrected(req, flag, branch, pos, vertical=False):
    ordinary = core.compute_price((req, flag))
    z, l, u = pos
    if z != 0 or branch in ("H0", "H1"):
        return ordinary
    assert not flag and branch in ("G270", "G150")
    if branch == "G150" and req[1][0] > 448:
        return ordinary
    n = 6 if branch == "G270" else 2 if not vertical and l >= 2 and u % 2 else 4
    other = virtual(req, branch)
    assert ordinary.keys() == other.keys()
    return {m: ((n - 1) * v + other[m] + n - 1) // n for m, v in ordinary.items()}


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross", "--vertical"}
    vertical = "--vertical" in sys.argv
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    for grid in (("333W", "555W") if vertical else ("313T", "353T")):
        shapes(grid)
    widths = set()
    tests = special = 0
    margins = {}
    branches = ("H0", "G270", "G150") if vertical else ("H0", "H1", "G270", "G150")
    for branch in branches:
        ninth = int(branch[1]) if branch[0] == "H" else None
        for p in files(branch, vertical):
            cert = json.load(gzip.open(p))
            cut, key, flags = decode(p)
            assert key == "1010Y" and flags[0] == "E"
            jobs = {}
            count = 0
            for k, v in cert:
                if k[0] != "p":
                    continue
                count += 1
                req, flag = core.request(cut, k, key)
                special += flag
                z, l, u = k[1:4]
                if z < 2:
                    n = len(req[0][0])
                    widths.add((z, l, u, key[:4], req[1], n, True))
                costs = corrected(req, flag, branch, (z, l, u), vertical)
                if (req, flag) in jobs:
                    assert jobs[req, flag] == costs
                jobs[req, flag] = costs
            margin = core.check(
                cut,
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352=flags[1],
                parity448=flags[2],
                ninth=ninth,
            )
            assert margin > 0
            print(branch, p.stem, count, margin, flush=True)
            margins[branch, p.stem] = margin
            tests += count
    assert len(margins) == (12 if vertical else 24)
    print("tests", tests, "special", special, "minimum", min(margins.values()))
    print("virtual prices", virtual.cache_info().misses, "widths", len(widths))
    for job in sorted(widths):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
