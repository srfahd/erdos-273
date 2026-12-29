"""Exclude 396 outside region 1 in the three remaining orientations."""

from functools import partial
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from extend355.confirm import core, verifier, shapes
from small270F.verify import tuples

original = core.low


def restrict(g, k, L, *args, mask, **kwargs):
    value = original(g, k, L, *args, **kwargs)
    for m, allowed in ((330, "1"), (378, "1"), (396, mask)):
        assert [*core.mixed, *core.retained(g)].count(m) == 1
        t = 12 if m == 396 else 6
        charge = [sum(L[p, m] for p in core.positions(t, r)) for r in range(t)]
        best = max(
            v for r, v in enumerate(charge) if str(3 * (r % 2) + r % 3) in allowed
        )
        assert max(charge) >= best >= 0
        value -= core.Q(max(charge) - best, core.S)
    return value


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for g in tuples:
        shapes(g)
        jobs = {}
        for k in ("0100Y", "0110Y", "1100Y"):
            mask = "035"
            path = here / f"{g}-{k}.gz"
            paths.add(path)
            cert = json.load(gzip.open(path))
            tests = double = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                pair = core.request(g, row, k)
                if pair not in jobs:
                    jobs[pair] = core.compute_price(pair)
                tests += 1
                double += pair[1]
            assert core.low is original
            core.low = partial(restrict, mask=mask)
            try:
                margin = core.check(
                    g,
                    k,
                    cert,
                    jobs,
                    verifier.B,
                    keep70=True,
                    boost=True,
                    parity112="E" if k[0] == "1" else "L",
                    tail_grid=True,
                )
            finally:
                core.low = original
            assert tests > 0 and margin > 0
            print(g, k, mask, tests, double, margin, flush=True)
            results.append((tests, double, margin))
    assert paths == set(here.glob("*.gz")) and len(paths) == len(results) == 27
    print(
        "files",
        len(paths),
        "tests",
        sum(x for x, y, z in results),
        "double events",
        sum(y for x, y, z in results),
        "minimum",
        min(z for x, y, z in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
