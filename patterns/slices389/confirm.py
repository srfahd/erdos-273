"""Direct rational calculation. Only the surviving odd slices of 28 and 40 contribute."""

from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, revised, request, tables, task, check


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    D = domain(6, 10)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    jobs = sorted(
        {request(k, D) for branch in forest.values() for k, v in branch if k[0] == "p"},
        key=lambda item: item[1:],
    )
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = []
    for side in (0, 1):
        for a in (0, 1, 3, 5):
            for b in (0, 1, 3, 5):
                if (a, b) == (0, 1):
                    continue
                key = f"{side}{a}{b}"
                v = check(
                    D,
                    {30: a, 42: b},
                    forest.pop(key),
                    B,
                    prices,
                    placements={10: (0, 1), 28: (1,), 40: (1 - side,)},
                )
                print(key, v, flush=True)
                margins.append(v)
    assert not forest and len(margins) == 30
    print("PASS", min(margins))


if __name__ == "__main__":
    run()
