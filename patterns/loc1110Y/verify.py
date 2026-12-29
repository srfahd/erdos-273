"""Price the additional regional addresses for 1110Y with 270 in region 0 and 198 in region 1."""

from functools import partial
from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from small1011.verify import grids, core, verifier, shapes, audit

active = grids
key = "1110Y"
original = core.low


def restrict(g, k, L, *args, locations, **kwargs):
    assert g in active and k == key
    charge = original(g, k, L, *args, **kwargs)
    assert set(locations) <= {330, 336, 378, 396}
    for m, mask in locations.items():
        assert m in core.mixed
        t = gcd(24, m)
        totals = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        limited = max(
            v for r, v in enumerate(totals) if str(3 * (r % 2) + r % 3) in mask
        )
        charge -= core.Q(max(totals) - limited, core.S)
    return charge


def evaluate(g, path, widths, jobs, locations):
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
            widths.add((z, l, u, key[:4], req[1], len(req[0][0]), True))
    assert core.low is original
    try:
        core.low = partial(restrict, locations=locations)
        m = core.check(
            g,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            extra44=g != "330T",
            tail_grid=True,
        )
    finally:
        core.low = original
    assert m > 0 and n > 0
    return n, d, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    assert len(active) == 9
    verifier.start(*map(Path, sys.argv[1:3]))
    results = []
    jobs = {}
    paths = set()
    widths = set()
    for g in active:
        shapes(g)
        inside = {}
        for m in (330, 378, 396):
            masks = ("0", "3", "5") if m == 396 and g in ("333T", "555T") else ("035",)
            assert sorted("".join(masks)) == list("035")
            for mask in masks:
                path = here / f"{g}-{m}-{mask}.gz"
                paths.add(path)
                row = evaluate(g, path, widths, jobs, {**inside, m: mask})
                results.append(row)
                print(g, m, mask, *row, flush=True)
            inside[m] = "1"
    assert paths == set(here.glob("*.gz")) and len(paths) == 31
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
