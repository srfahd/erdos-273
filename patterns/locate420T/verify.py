"""Place 420 in region 1 when 180 lies in region 0."""

from collections import Counter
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


def limits(z, l, u, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    if z == 0 or branch.marked is not None:
        return prior.widths(z, l, u, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1010" and kwargs["align112"] and n == 81
    return combined_widths(l, u, caps, branch.column)


@cache
def combined_widths(l, u, caps, col):
    high, pure = Counter(), Counter()
    for q in range(0, 8, 2):
        a, b = base.new_widths(l, u, caps, q, col)
        high |= a
        pure |= b
    return high, pure


class Branch(Case):
    def admitted(self, m, r, z):
        if m == 180:
            return super().admitted(m, r, z)
        assert m == 240
        return z == 0 and r // 2 % 4 == 3


def low(grid, key, L, *args, **kwargs):
    (branch,) = (x for x in args if isinstance(x, Branch))
    charge = prior.restrict(grid, key, L, *args, **kwargs)
    assert 420 in base.unrestricted and gcd(420, 24) == 12
    fees = [sum(L[pos, 420] for pos in core.positions(12, r)) for r in range(12)]
    allowed = [
        r for r in range(12) if (r % 2 == 1 if branch.method == "S" else r % 6 == 0)
    ]
    return charge - Q(max(fees) - max(fees[r] for r in allowed), core.S)


@cache
def price2(req, short70, method):
    if not method:
        return virtual(req, "G270") if short70 else core.compute_price((req, False))
    assert mixed[420] == (2, 1, 1, 1, 0) and mixed[70] == (1, 0, 1, 1, 0)
    change = {"G": (2, 2, 1, 1, 0), "F": (2, 1, 2, 1, 0), "H": (4, 1, 1, 1, 0)}
    labels = {**mixed, 420: change[method]}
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
    assert method in "SFGH"
    terms = []
    for short, n in [(False, 6 - deep), (True, deep)]:
        for alt, m in {
            "S": [("", 4)],
            "H": [("H", 4)],
            "G": [("G" if short else "", 4)],
            "F": [("", 3), ("F", 1)],
        }[method]:
            terms.append((m * n, price2(req, short, alt)))
    return {k: (sum(w * v[k] for w, v in terms) + 23) // 24 for k in mixed}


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
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    g = sys.argv[3]
    assert g in ("333T", "555T")
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(g)
    for z in range(2):
        assert core.geometry(g, z, 1, 0)[0][0] == (128,) * 81
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        base.grid, core.weights, core.low = g, limits, low
        for b, c, s in product("LS", "LS", range(8)):
            flags = "E" + b + c
            t = s - 4 if s in (5, 6) else s
            path = here / g / f"{flags}-{t}.gz"
            paths.add(path)
            row = []
            for method in "GFHS":
                split = g == "333T" and flags == "ESS" and s in (1, 5) and method == "G"
                for q in (range(0, 8, 2) if split else (None,)):
                    branch = Branch(3, 0, 1, 1, method, q, "0", s, -1)
                    n, d, gap = evaluate(g, branch, flags, path)
                    results.append((n, d, gap))
                    row.append(gap)
            print(g, flags, s, n, d, *row, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set((here / g).glob("*.gz")) and len(paths) == 24
    assert len(results) == 128 + 6 * (g == "333T")
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
    )
    print("minimum", min(x[2] for x in results))
    print("PASS")


if __name__ == "__main__":
    run()
