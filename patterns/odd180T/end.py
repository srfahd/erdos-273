"""Exclusion of 180 in region 1 on 333T by the low targets at 70 and 280."""

from dataclasses import dataclass
from functools import cache
from pathlib import Path
import gzip, json, sys
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd180T import three
from odd180T.three import base, first, grid, Q, core, verifier
from fine70.replay import independent, mixed


@dataclass(frozen=True)
class Mark(three.Mark):
    digit: str = "S"
    col240: int = -1

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 200 * (z == 0 and q == self.col240)

    def loss(self, z, level, arm, cap, n):
        # Keep the physical locations of 750 and 240 but take no overlap credit.
        bands, excess = first.Mark.loss(self, z, level, arm, cap, n)
        assert not excess and self.rule == "odd" and self.quarter == 3
        return bands, excess


@cache
def virtual(req, a, b, tag):
    assert mixed[70] == (1, 0, 1, 1, 0) and mixed[280] == (3, 0, 1, 1, 0)
    labels = {
        **mixed,
        70: (1, 2 * a, 1, 1, 0),
        280: (3 + int(tag == "H"), 2 * a * int(tag == "G"), 1 + b, 1, 0),
    }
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
def price(pair, tag):
    req, flag = pair
    if tag == "plain":
        return core.compute_price(pair)
    if tag == "S":
        return base.price(pair, "G270")
    assert not flag and tag in ("G", "H", "F")
    terms = []
    for a, b in product((0, 1), repeat=2):
        f = int(tag == "F" and req[1][0] <= 448)
        v = (1 if a else 5) * (f if b else 4 - f)
        if v:
            terms.append((v, virtual(req, a, b, tag)))
    assert sum(v for v, p in terms) == 24 and all(
        p.keys() == terms[0][1].keys() for v, p in terms
    )
    return {m: (23 + sum(v * p[m] for v, p in terms)) // 24 for m in terms[0][1]}


def restrict(cut, k, L, *args, **kwargs):
    (branch,) = (item for item in args if isinstance(item, Mark))
    charge = three.restrict(cut, k, L, *args, **kwargs)
    assert 280 in base.unrestricted
    fees = [sum(L[pos, 280] for pos in core.positions(8, r)) for r in range(8)]
    best = max(fees[int(branch.digit == "S") :: 2])
    return charge - Q(max(fees) - best, core.S)


def evaluate(branch, suffix, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        tests += 1
        weight += v
        pair = core.request(grid, row, base.key, physical=branch)
        special += pair[1]
        z = row[1]
        value = price(pair, branch.digit if z == 0 else "plain")
        assert jobs.setdefault(pair, value) == value
    margin = core.check(
        grid,
        base.key,
        cert,
        jobs,
        verifier.B,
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


def cases():
    for suffix in base.strings:
        for tag in "SHFG":
            cols = (-2, *range(8)) if (suffix, tag) == ("ESL", "G") else (-1,)
            for col in cols:
                name = suffix + "-" + tag + ("" if col == -1 else str(col % 2))
                yield suffix, tag, col, name


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    paths = set()
    results = []
    try:
        core.low = restrict
        core.weights = three.modified
        for suffix, tag, col, name in cases():
            path = here / "at280" / (name + ".gz")
            paths.add(path)
            row = []
            for third, octant in product((0, 1), (3, 7)):
                branch = Mark(-1, 1, 1, third, "G270", col, "odd", 3, tag, octant)
                n, d, g = evaluate(branch, suffix, path)
                row.append(g)
                results.append((n, d, g))
            print(grid, suffix, tag, col, n, d, *row, flush=True)
    finally:
        core.low = base.original_low
        core.weights = base.ordinary
    assert paths == set((here / "at280").glob("*.gz"))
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
