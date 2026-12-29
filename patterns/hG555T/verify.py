"""Exclusion of a common digit at 280 in 555T with 180 in region 0."""

from functools import cache
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from locate420T import verify as first
from locate420T.verify import core, base, key, Q, mixed, independent, Branch, prior

grid = "555T"


@cache
def virtual(req):
    assert mixed[70] == (1, 0, 1, 1, 0) and mixed[280] == (3, 0, 1, 1, 0)
    labels = {**mixed, 70: (1, 2, 1, 1, 0), 280: (3, 2, 1, 1, 0)}
    if "--fast" not in sys.argv:
        return independent(req, labels)
    from all270 import signed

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


@cache
def price(pair, mode):
    req, flag = pair
    if mode == "plain":
        return core.compute_price(pair)
    assert not flag
    full = core.compute_price(pair)
    cut = virtual(req)
    assert mode in (1, 4) and full.keys() == cut.keys()
    return {m: ((6 - mode) * v + mode * cut[m] + 5) // 6 for m, v in full.items()}


def restrict(cut, k, L, *args, **kwargs):
    charge = prior.restrict(cut, k, L, *args, **kwargs)
    assert 280 in base.unrestricted and 420 in base.unrestricted
    for m, t, allowed in ((280, 8, (0, 4)), (420, 12, (4, 10))):
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        charge -= Q(max(fees) - max(fees[r] for r in allowed), core.S)
    return charge


def evaluate(branch, suffix, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        tests += 1
        weight += v
        pair = core.request(grid, row, key, physical=branch)
        special += pair[1]
        z, l, u = row[1:4]
        mode = "plain" if z else (4 if l >= 2 and u % 2 else 1)
        value = price(pair, mode)
        assert jobs.setdefault(pair, value) == value
    margin = core.check(
        grid,
        key,
        cert,
        jobs,
        base.verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        parity352=suffix[1],
        parity448=suffix[2],
        physical=branch,
        tail_grid=True,
    )
    assert weight and margin > 0
    return tests, special, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    for z in range(2):
        assert core.geometry(grid, z, 1, 0)[0][0] == (128,) * 81
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        base.grid, core.weights, core.low = grid, first.limits, restrict
        for suffix in ("ELL", "ELS", "ESL", "ESS"):
            for col in range(8):
                idx = col % 4
                path = here / "weights" / f"{suffix}-{idx}.gz"
                paths.add(path)
                branch = Branch(3, 0, 1, 1, "G", None, "0", col, -1)
                n, d, g = evaluate(branch, suffix, path)
                results.append((n, d, g))
                print(grid, suffix, col, n, d, g, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set((here / "weights").glob("*.gz"))
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(r[0] for r in results),
        "double events",
        sum(r[1] for r in results),
    )
    print("minimum", min(r[2] for r in results))
    print("PASS")


if __name__ == "__main__":
    run()
