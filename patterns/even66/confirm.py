"""Independent exact replay for 0100303 and 0100503."""

import sys, gzip, json
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import check, task, request, tables, revised, regions, domain, key


def run(folder=here, sixty=0, large88=False):
    assert not large88 or sixty == 1
    assert sixty in (0, 1)
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    cuts = set()
    for a, b, c, u, v, p in product(
        regions, regions, regions, regions, regions, (0, 3)
    ):
        cut = key(a, b, c, u, v, p)
        if cut is None:
            assert a == b == c and a in (3, 5) and u == v == 8 - a
            cut = str(a) * 3 + ("T" if p else "D")
        cuts.add(cut)
    assert len(cuts) == 35
    jobs, rows, names = set(), [], set()
    for cut in sorted(cuts):
        D = domain(cut)
        group = "J" if (folder / ("J-" + cut + ".gz")).exists() else "35"
        for letter in ("0" if sixty and not large88 else "") + group:
            name = letter + "-" + cut
            names.add(name)
            cert = json.load(gzip.open(folder / (name + ".gz")))
            jobs.update(request(k, D, sixty) for k, v in cert if k[0] == "p")
            rows.append(
                (
                    "010" + str(sixty) + letter + ("00" if large88 else "03"),
                    cut,
                    D,
                    cert,
                )
            )
    assert {p.stem for p in folder.glob("*.gz")} == names
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = [check(*row, B, prices) for row in rows]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
