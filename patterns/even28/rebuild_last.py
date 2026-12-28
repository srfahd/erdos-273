"""Check the final quarter comparison against the independent kernel."""

from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from quarter389.confirm import tables, request, task, check
from high389.confirm import revised

if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    cap = revised(note, update)
    cert = json.load(gzip.open(here / "last.json.gz"))
    jobs = sorted({request(k, 6) for k, v in cert if k[0] == "p"}, key=lambda t: t[1:])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    print("margin", check(0, cert, prices, cap, b=6))
