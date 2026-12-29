"""Fuse 28 with 112 in the mixed comparison when their binary supports are disjoint."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
from math import lcm
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from chain270Z import check as core
from lifts396Z.audit import next_frontier
from row270 import sieve

if "--fast" in sys.argv:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
if "--signed" in sys.argv:
    from all270 import signed


def cases():
    _, left, _ = next_frontier()
    for cut, tags in sorted(left.items()):
        for addr in sorted({int(t[1]) for t in tags}):
            dest = (0,) if addr == 1 else (0, 1)
            yield f"{cut}-{addr}", cut, addr, {
                198: dest, 330: dest, 112: (0, 1), 196: (0, 1)
            }


def plain(req, data):
    """Integer events with the rank-zero correction before rounding."""
    shape, caps, order, bands = req
    scale = lcm(*(x.denominator for line in bands for x in line))
    events = []
    for (a, b), (n, _) in sieve.histogram(shape, sieve.A, sieve.J).items():
        active = {m: t[2:] for m, t in data.items() if t[0] <= a and t[1] <= b}
        events.append((n * scale, active))
        discount = bands[int(b == 1)][min(a, 4) - 1]
        if discount:
            events.append((-n * int(discount * scale), {m: t for m, t in active.items() if m % 5}))
    vals = sieve.experiment(caps, 5, 0)(order, events)
    return {m: -((-t) // scale) for m, t in vals.items()}


def kernel(req, depth):
    data = core.mixed
    assert data[28] == (2, 0, 0, 1, 0)
    assert data[112] == (4, 0, 0, 1, 0)
    new = depth, 0, 0, 1, 0
    if "--fast" in sys.argv:
        pair = sieve.accelerated(req[0])
        old = pair.labels
        pair.labels = {**old, 28: new}
        try:
            return sieve.accelerate(req)
        finally:
            pair.labels = old
    if "--signed" in sys.argv:
        old = signed.mixed
        signed.mixed = {**old, 28: new}
        try:
            return signed.task(req)
        finally:
            signed.mixed = old
    return plain(req, {**data, 28: new})


from eighths import split

def price(job):
    req, z, addr = job
    shape, caps, order, bands = req
    if set(shape[0]) != {128}:
        return kernel(req, 2)
    order = tuple(m for m in order if m != 112) + (112,)
    first, rest = split(caps[0], z, addr, len(shape[0]))
    half = kernel((shape, caps, order, rest), 2)
    full = kernel((shape, caps, order, first), 1)
    result = {m: (3 * half[m] + full[m] + 3) // 4 for m in order}
    result[112] = 0
    return result


def run():
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    assert sys.argv[4:] in ([], ["--fast"], ["--signed"])
    jobs = set()
    rows = []
    for name, cut, address, others in cases():
        D = core.domain(cut)
        assert all((set(shape[0]) == {128}) == (z < 2) for z, (shape, _) in D.items())
        cert = json.load(gzip.open(here / (name + ".gz")))
        rows.append((name, cut, D, cert, address, others))
        jobs.update((core.request(k, D, address), k[1], address) for k, _ in cert if k[0] == "p")
    assert {name for name, *_ in rows} == {p.stem for p in here.glob("*.gz")}
    jobs = sorted(jobs)
    print("files", len(rows), "orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(price, jobs, chunksize=4)))
    costs = {}
    for (req, z, addr), val in prices.items():
        prev = costs.setdefault(addr, {}).setdefault(req, val)
        assert val == prev
    margins = [
        core.check(name, cut, D, cert, B, costs[address], address, others)
        for name, cut, D, cert, address, others in rows
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
