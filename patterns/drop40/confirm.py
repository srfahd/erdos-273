"""Recalculate the missing-40 branches with the independent rational kernel."""

from pathlib import Path
import gzip, json, sys
from concurrent.futures import ProcessPoolExecutor

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, request, check, revised, task, tables


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    forest = json.load(gzip.open(here / "cert.json.gz"))
    jobs, cases = set(), []
    for a, b in [(6, 10), (6, 66), (10, 34), (10, 6), (10, 3)]:
        D = domain(a, b)
        branch = forest.pop(f"{a}-{b}")
        assert set(branch) == set("0135" if b % 2 else "035")
        for z, cert in sorted(branch.items()):
            jobs.update(request(k, D) for k, v in cert if k[0] == "p")
            cases.append((a, b, D, int(z), cert))
    assert not forest and len(cases) == 16
    jobs = sorted(jobs, key=lambda t: t[1:])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    places = {10: (0, 1), 28: (0, 1), 40: ()}
    for a, b, D, z, cert in cases:
        value = check(D, {30: z}, cert, B, prices, placements=places)
        print(a, b, z, value, flush=True)


if __name__ == "__main__":
    run()
