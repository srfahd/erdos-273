"""Independent check of the four physical list prices and of the regional margins."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from col88 import confirm as c

if "--fast" in sys.argv:
    from loss0100.fast import task
else:
    from loss0100.occupancy import task


def increment(i, j):
    Q = c.Q
    spare = Q(max(0, i - 208), 160)
    zero = Q(800 - max(448, i), 1000 - i)

    def loss(rows):
        return Q(max(0, 1000 * rows - 7 * j), 7000 - 7 * j)

    def cost(rows, targets):
        x = max(Q(), targets - spare)
        lo = int(x)
        v = x - lo
        band = (1 - v) * loss(rows + lo) + v * loss(rows + lo + 1)
        return zero * loss(rows) + Q(160 * band + 40 * loss(rows + targets), 1000 - i)

    first = cost(2, 2) - cost(2, 1)
    second = cost(2, 2) - cost(1, 2)
    third = cost(3, 2) - cost(2, 2)
    assert 0 <= first <= min(second, third / 2)
    return Q(23, 77) * min(first, second, third / 2)


def corrected(cut, D, cert, B, prices, allowed):
    base = c.signed_floor(cut, D, cert, B, prices, "F", omit=None, extra=allowed)
    n = len(D[1][0][0])
    assert D[1][0][1] == 5 and 77 <= n <= 81 and set(D[1][0][0]) == {128}
    units = sum(v for row, v in cert if row[0] == "p")
    gain = sum(
        v * increment(row[3], row[4])
        for row, v in cert if row[0] == "p" and row[1] == 1
    )
    margin = base + gain * n * 10**15 // (486 * units)
    assert margin > 0
    print("0100000", cut, margin, flush=True)
    return margin


def run():
    note, update = map(Path, sys.argv[1:3])
    c.tables(note)
    B = c.revised(note, update)
    jobs, rows = set(), {}
    for cut in sorted(c.cuts()):
        D = c.domain(cut)
        cert = json.load(gzip.open(here / f"F-{cut}.gz"))
        jobs.update(c.request(k, D, "F") for k, v in cert if k[0] == "p")
        rows[cut] = D, cert
    assert {f.stem for f in here.glob("*.gz")} == {"F-" + cut for cut in rows}
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    allowed = {126: (1,), 210: (1,), 198: (0, 1), 270: (0, 1), 330: (0, 1)}
    margins = [
        corrected(cut, D, cert, B, prices, allowed)
        for cut, (D, cert) in rows.items()
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
