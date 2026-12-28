"""Independent rational calculation with the trimmed price at 96."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, revised, request, tables, task, check, Q, up


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    D = domain(6, 10)
    assert D[5][1][96] == up(Q(1, 96))
    D[5][1][96] = up(Q(2, 288))
    forest = json.load(gzip.open(here / "cut96.json.gz"))
    jobs = sorted(
        {request(k, D) for branch in forest.values() for k, v in branch if k[0] == "p"},
        key=lambda item: item[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    for z in (0, 1):
        fixed = {30: 0, 42: 1, 60: z, 66: 1, 96: 5}
        placements = {m: (0, 1) for m in (10, 22, 40, 70, 88, 100)}
        placements[28] = ()
        print(z, check(D, fixed, forest.pop(str(z)), B, prices, placements=placements))
    assert not forest
    print("PASS")


if __name__ == "__main__":
    run()
