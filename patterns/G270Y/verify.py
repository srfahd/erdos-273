"""Exclude the common digit at 270 in the remaining orientation."""

from fractions import Fraction as Q
from functools import partial
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loc1110Y.verify import core, verifier, grids, shapes, restrict, original, key
from why336Y.verify import widths, ordinary
from twins1111.verify import finish
from functools import cache


@cache
def prices(req, flag, pos, rows=72):
    assert rows in (54, 72)
    z, l, u = pos
    first = finish.price(req, flag, pos, "G")
    if z or u % 2:
        return first
    n = len(req[0][0])
    assert not flag and n in (80, 81)
    assert finish.mixed[70] == (1, 0, 1, 1, 0)
    labels = {**finish.mixed, 70: (2 if l == 1 else 1, 2, 1, 1, 0)}
    if "--fast" in sys.argv:
        from all270 import signed

        old = signed.mixed
        assert old == finish.mixed
        try:
            signed.mixed = labels
            second = signed.task(req)
        finally:
            signed.mixed = old
        if "--cross" in sys.argv:
            assert second == finish.independent(req, labels)
    else:
        second = finish.independent(req, labels)
    assert first.keys() == second.keys()
    return {
        m: ((rows - 27) * v + (n - rows) * second[m] + (n - 28)) // (n - 27)
        for m, v in first.items()
    }


def compare(g, flags, cert, octant):
    assert octant in (-1, 0, 2, 4, 6)
    jobs = {}
    tests = double = weight = 0
    bonus = Q()
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request(g, row, key)
        z, l, u = row[1:4]
        cost = prices(*pair, (z, l, u))
        assert jobs.setdefault(pair, cost) == cost
        weight += v
        tests += 1
        double += pair[1]
        if not z:
            n = len(pair[0][0][0])
            assert n == 81 - int(g == "330T")
            bonus += v * Q(
                (112 * core.inside(1, l, u) + 88 * core.inside(3, l, u)) * (n - 72),
                24 * 81 * (1000 - row[4]),
            )

    def limited(*args, **kwargs):
        # Deduct the credit from the total charge once, after address selection.
        v = restrict(*args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
        assert 0 <= bonus <= v
        L = args[2]
        fees = [sum(L[pos, 336] for pos in core.positions(24, r)) for r in range(24)]
        b = max(
            f
            for r, f in enumerate(fees)
            if r % 6 == 4 and r % 4 == 0 and (octant < 0 or r % 8 == (2 * octant) % 8)
        )
        result = v - bonus - Q(max(fees) - b, core.S)
        assert result >= 0
        return result

    assert core.low is original and weight > 0
    core.low = limited
    core.weights = partial(widths, region=1 if octant >= 0 else -1, octant=octant)
    try:
        margin = core.check(
            g,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            tail_grid=True,
            extra44=False,
        )
    finally:
        core.low = original
        core.weights = ordinary
    assert margin > 0 and tests > 0
    return tests, double, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1110Y" and core.low is original and core.weights is ordinary
    verifier.start(*map(Path, sys.argv[1:3]))
    results = []
    used = set()
    for g in grids:
        shapes(g)
        for flags in ("ELL", "ELS", "ESL", "ESS"):
            name = f"{g}-{key}-{flags}.gz"
            path = here / name
            if not path.exists():
                path = here.parent / "digit1110Y" / name
            used.add(path)
            cert = json.load(gzip.open(path))
            for octant in ((0, 2, 4, 6) if (g, flags) == ("333T", "ESL") else (-1,)):
                values = compare(g, flags, cert, octant)
                print(g, flags, octant, *values, flush=True)
                results.append(values)
    local = {p for p in used if p.parent == here}
    assert local == set(here.glob("*.gz")) and len(local) == 6
    assert len(used) == 36 and len(results) == 39
    print(
        "files",
        len(used),
        "new",
        len(local),
        "comparisons",
        len(results),
        "tests",
        sum(v[0] for v in results),
        "double events",
        sum(v[1] for v in results),
    )
    print("minimum", min(v[2] for v in results))
    print("PASS")


if __name__ == "__main__":
    run()
