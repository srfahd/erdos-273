"""Restrict 198, with 112 in the half of 28 and 270 in region 1."""

from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from bothD.confirm import core, verifier, shapes, audit

grids = ("333D", "555D", "330T", "331T", "333T", "335T", "551T", "553T", "555T")
original = core.low


def restrict(g, k, L, *args, places=(3, 5), **kwargs):
    assert g in grids and k in ("1011", "1111")
    assert 198 in core.mixed and gcd(24, 198) == 6
    charge = original(g, k, L, *args, **kwargs)
    totals = [sum(L[pos, 198] for pos in core.positions(6, r)) for r in range(6)]
    return charge - core.Q(max(totals) - max(totals[r] for r in places), core.S)


def run(folder=here, places=(3, 5), active=grids, key="1011"):
    assert key in ("1011", "1111") and set(active) <= set(grids)
    assert len(set(active)) == len(active) > 0 and places in ((3, 5), (0,), (0, 3, 5))
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    results = []
    jobs = {}
    paths = set()
    widths = set()
    assert core.low is original
    try:
        core.low = lambda *a, **kw: restrict(*a, places=places, **kw)
        for g in active:
            shapes(g)
            path = folder / f"{g}-{key}-E.gz"
            paths.add(path)
            cert = json.load(gzip.open(path))
            n = d = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                pair = core.request(g, row, key)
                if pair not in jobs:
                    jobs[pair] = core.compute_price(pair)
                n += 1
                d += pair[1]
                z, l, u = row[1:4]
                if z < 2:
                    req = pair[0]
                    widths.add((z, l, u, key, req[1], len(req[0][0]), True))
            m = core.check(
                g,
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                extra44=g[2] != "0",
                tail_grid=True,
            )
            assert m > 0 and n > 0
            results.append((n, d, m))
            print(g, n, d, m, flush=True)
    finally:
        core.low = original
    assert paths == set(folder.glob("*.gz")) and len(paths) == len(active)
    for job in sorted(widths):
        audit(*job)
    print(
        "files",
        len(paths),
        "tests",
        sum(r[0] for r in results),
        "double events",
        sum(r[1] for r in results),
        "width checks",
        len(widths),
    )
    print("minimum", min(r[2] for r in results))
    print("PASS")


if __name__ == "__main__":
    run()
