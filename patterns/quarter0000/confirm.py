"""Recompute quarter certificates omitting 88 from region zero."""

from concurrent.futures import ProcessPoolExecutor
from math import gcd
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "quarter66")]
from quarter66 import confirm as core

key = "2220J"


def cases():
    for cut in ("333T", "555T", "333D", "555D"):
        for mask in ("0", "1", "35"):
            yield cut, mask


def restricted(mask):
    assert mask in ("0", "1", "35")

    def low(cut, code, L, R):
        assert code == key
        direct = {30: "0", 42: "1", 60: "0", 66: "0", 150: "0", 198: mask}
        large = {10, 22, 28, 40, 70, 88, 100, 250}
        if cut.endswith("D"):
            large.add(256)
        labels = list(core.mixed) + list(core.retained(cut))
        assert len(labels) == len(set(labels))
        assert large | direct.keys() <= set(labels)
        assert all(m % 6 == 0 for m in direct)

        def allowed(m, r):
            if m in large and r % 2:
                return False
            if m in direct and str(3 * (r % 2) + r % 3) not in direct[m]:
                return False
            if m == 28:
                return r % 4 == 0
            if m == 40:
                return r % 8 in (0, 2)
            return True

        def charge(m):
            t = gcd(24, m)
            return max(
                sum(L[pos, m] for pos in core.positions(t, r) if m != 88 or pos[0] == 1)
                for r in range(t)
                if allowed(m, r)
            )

        def tail(j, g):
            t = 8 * 3**j
            return max(sum(R[pos, g] for pos in core.positions(t, r)) for r in range(t))

        return core.Q(sum(map(charge, labels)), core.S) + sum(
            cost * tail(j, g) for (j, g), cost in core.tail.items()
        )

    return low


def main():
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    if "--fast" in sys.argv:
        from loss0100.fast import task
    else:
        from loss0100.occupancy import task
    data = {}
    jobs = set()
    for cut, mask in cases():
        name = f"{cut}-{key}-{mask}.gz"
        cert = json.load(gzip.open(here / name))
        data[cut, mask] = cert
        for k, _ in cert:
            if k[0] == "p":
                assert k[1] != 0 or k[-1][-1] == 88
                jobs.add(core.request(cut, k, key))

    jobs = sorted(jobs)
    print("jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for (cut, mask), cert in data.items():
        core.low = restricted(mask)
        margin = core.check(cut, key, cert, prices, B)
        print(cut, mask, margin, flush=True)
        margins.append(margin)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    main()
