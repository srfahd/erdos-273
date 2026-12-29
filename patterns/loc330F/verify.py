"""Exclude 330 outside region 1 in the four remaining orientations."""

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
    assert [*core.mixed, *core.retained(g)].count(330) == 1
    assert mask in ("035", "0", "35")
    charge = [sum(L[p, 330] for p in core.positions(6, r)) for r in range(6)]
    allowed = max(v for r, v in enumerate(charge) if str(3 * (r % 2) + r % 3) in mask)
    assert max(charge) >= allowed >= 0
    return value - core.Q(max(charge) - allowed, core.S)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = set()
    results = []
    for g in tuples:
        shapes(g)
        jobs = {}
        for k in ("0100Y", "0110Y", "1000Y", "1100Y"):
            split = (g, k) in (("333T", "0100Y"), ("333T", "0110Y"), ("555T", "0110Y"))
            for mask in (("0", "35") if split else ("035",)):
                path = here / f"{g}-{k}-{mask}.gz"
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
    assert paths == set(here.glob("*.gz")) and len(paths) == len(results) == 39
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
