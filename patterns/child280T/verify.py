"""Mixed prices for 280 on the digit of 150 or that of 70."""

from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from common180T.verify import core, base, key, Q, virtual, Case

from common180T import verify as prior
from fine70.replay import mixed, independent


from locate420T.verify import Branch, limits


def low(grid, key, L, *args, **kwargs):
    charge = prior.restrict(grid, key, L, *args, **kwargs)
    for m, residues in ((280, (0, 4)), (420, (4, 10))):
        assert m in base.unrestricted
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        charge -= Q(max(fees) - max(fees[r] for r in residues), core.S)
    return charge


@cache
def price2(req, short70, method):
    if not method:
        return virtual(req, "G270") if short70 else core.compute_price((req, False))
    assert mixed[280] == (3, 0, 1, 1, 0) and mixed[70] == (1, 0, 1, 1, 0)
    change = {"G": (3, 2, 1, 1, 0), "F": (3, 0, 2, 1, 0)}
    labels = {**mixed, 280: change[method]}
    if short70:
        labels[70] = (1, 2, 1, 1, 0)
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
def combined(pair, deep, method, cap):
    if deep == 0:
        return core.compute_price(pair)
    req, flag = pair
    assert not flag and deep in (1, 4)
    if method == "F" and req[1][0] > cap:
        method = "S"
    assert method in "SFG"
    terms = []
    for short, n in [(False, 6 - deep), (True, deep)]:
        for alt, m in {
            "S": [("", 20)],
            "G": [("G" if short else "", 20)],
            "F": [("", 13), ("F", 7)],
        }[method]:
            terms.append((m * n, price2(req, short, alt)))
    return {k: (sum(w * v[k] for w, v in terms) + 119) // 120 for k in mixed}


def evaluate(grid, branch, flags, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = w = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        pair = core.request(grid, row, key, physical=branch)
        tests += 1
        special += pair[1]
        w += v
        short = 0 if z else 4 if l >= 2 and u % 2 else 1
        cost = combined(
            pair, short, branch.method, 456 if l == 1 else 496 if u % 2 else 656
        )
        assert jobs.setdefault(pair, cost) == cost
    margin = core.check(
        grid,
        key,
        cert,
        jobs,
        base.verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        parity352=flags[1],
        parity448=flags[2],
        physical=branch,
        tail_grid=True,
    )
    assert w > 0 and margin > 0
    return tests, special, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    base.verifier.start(*map(Path, sys.argv[1:3]))
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        core.weights, core.low = limits, low
        for g in ("555T", "333T"):
            base.grid = g
            base.shapes(g)
            for z in range(2):
                assert core.geometry(g, z, 1, 0)[0][0] == (128,) * 81
            for b, c in product("LS", repeat=2):
                flags = "E" + b + c
                for s in (range(8) if g == "333T" else (-1,)):
                    tag = "X" if s < 0 else str(s if s <= 4 else s - 4)
                    path = here / f"{g}-{flags}-{tag}.gz"
                    paths.add(path)
                    branch = Branch(3, 0, 1, 1, "F", None, "0", s)
                    t, d, m = evaluate(g, branch, flags, path)
                    results.append((t, d, m))
                    print(g, flags, s, t, d, m, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set(here.glob("*.gz")) and len(results) == 36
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
