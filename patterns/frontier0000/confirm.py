"""Rational audit for signed trials. Does not assert any exclusions."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
p = Path(__file__).resolve().parent
sys.path.insert(0, str(p.parent))
from col88 import confirm as c

if "--fast" in sys.argv:
    from loss0100.fast import task
else:
    from loss0100.occupancy import task


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    c.tables(note)
    B = c.revised(note, update)
    prices = {}
    jobs = set()
    rows = {}
    for cut, idx in product(("333D", "333T", "555D", "555T"), (0, 1)):
        cert = json.load(gzip.open(p / f"{cut}-{idx}.gz"))
        D = c.domain(cut)
        jobs.update(c.request(k, D, "F") for k, v in cert if k[0] == "p")
        rows[cut, idx] = D, cert
    jobs = sorted(jobs)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    print("geometry 198 270 330 floor")
    score = {}
    for (cut, idx), (D, cert) in rows.items():
        for a, b in product((0, 1), repeat=2):
            fixed = {126: (1,), 210: (1,), 198: (idx,), 270: (a,), 330: (b,)}
            v = c.signed_floor(cut, D, cert, B, prices, "F", omit=None, extra=fixed)
            assert v < 0
            print(cut, idx, a, b, v)
            score[cut, str(idx), 2 * a + b] = v
    diffs = []
    for row in (p / "signed.txt").read_text().splitlines()[1:]:
        cut, z, *values = row.split()
        assert len(values) == 4
        for i, v in enumerate(values):
            diffs.append(score[cut, z, i] - int(v))
    assert len(diffs) == 32 and min(diffs) >= 0 and max(diffs) <= 4
    print("Signed rational floors all negative, delta", min(diffs), max(diffs))
