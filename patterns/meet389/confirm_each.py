"""Recompute the four additional leaves for a second private residue."""

from confirm import (
    sys,
    Path,
    tables,
    revised,
    domain,
    json,
    gzip,
    here,
    request,
    ProcessPoolExecutor,
    task,
    check,
)


def verify():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    D = domain(6, 10)
    assert D[0] == D[1]
    forest = json.load(gzip.open(here / "each.json.gz"))
    assert set(forest) == {"10", "13", "3", "5"}
    jobs = {request(k, D) for cert in forest.values() for k, v in cert if k[0] == "p"}
    jobs = sorted(jobs, key=lambda r: r[1:])
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    for path in sorted(forest):
        placements = {10: (0, 1), 28: (3, 5), 40: (1,)}
        if len(path) == 2:
            placements[22] = (0, 1) if path[1] == "0" else (3, 5)
        v = check(D, {30: int(path[0])}, forest[path], B, prices, placements=placements)
        print(path, v, flush=True)


if __name__ == "__main__":
    verify()
