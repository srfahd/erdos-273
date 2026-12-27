"""Price each virtual-slot certificate by independent exact rank integration."""

import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from paths389 import paths, changed, here, name

sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, request, check, revised, tables
from kernel import mixed, ranks, experiment


@lru_cache(maxsize=32)
def events(slots, shape, p, t):
    # The binary and ternary support as well as all three other exponents
    # are those of 280, regardless of the name of the slot.
    out = []
    for size, eligible in ranks(shape, p, t):
        active = eligible.copy()
        for m in slots:
            active.pop(m, None)
            if 280 in eligible:
                active[m] = eligible[280]
        out.append((size, active))
    return out


def price(job):
    mode, (shape, caps, p, t, order) = job
    assert len(order) == len(mixed) and set(order) == set(mixed)
    return experiment(caps, p, t)(order, events(changed(mode), shape, p, t))


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        for mode in ("both", "m28", "m40"):
            jobs, tests = set(), []
            for a, b, path, assignment, cert in paths(mode):
                D = domain(a, b)
                jobs.update(request(k, D) for k, v in cert if k[0] == "p")
                slots = changed(mode)
                dest = {10: (0, 1)}
                for m in (28, 40):
                    dest[m] = (0, 1) if m in slots else (3, 5)
                for m, z in assignment.items():
                    dest[m] = (z,) if m % 3 == 0 else ((0, 1) if z == 0 else (3, 5))
                tests.append((name(a, b), path or "*", D, dest, cert))
            jobs = sorted(jobs, key=lambda r: r[1:])
            costs = dict(
                zip(jobs, pool.map(price, ((mode, j) for j in jobs), chunksize=3))
            )
            for key, path, D, dest, cert in tests:
                gap = check(D, {}, cert, B, costs, placements=dest)
                print(mode, key, path, gap, flush=True)


if __name__ == "__main__":
    run()
