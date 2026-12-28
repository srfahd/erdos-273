"""Independent replay with the original 144-grid, including in spawned workers."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys, gzip, json

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from force389 import confirm as H
from high389.confirm import revised

H.head[72] = 6
assert [sum(H.geometry(z, 2)[0]) // 3 for z in (0, 1, 3, 5)] == [24, 24, 4, 6]


def main():
    note, update = map(Path, sys.argv[1:3])
    H.tables(note)
    B = revised(note, update)
    records = json.load(gzip.open(here / "split.gz"))
    jobs = sorted(
        {H.request(k) for cert in records.values() for k, v in cert if k[0] == "p"},
        key=lambda t: t[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(H.job, jobs, chunksize=4)))
    for path, cert in sorted(records.items()):
        print(path, H.check(path, cert, prices, B), flush=True)
    print("PASS")


if __name__ == "__main__":
    main()
