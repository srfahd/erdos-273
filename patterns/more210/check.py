"""Verify the digit constraints in the other 33 geometries."""

from concurrent.futures import ProcessPoolExecutor
import gzip
from itertools import product
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
mode = sys.argv[3]
assert mode in ("distinct", "shared", "trimdistinct", "trimshared")
folder = here / mode
module = "digit210" if mode.endswith("distinct") else "join210"
sys.path[:0] = [str(here.parent / module), str(here.parent)]
if mode.endswith("distinct"):
    from digit210 import check as core
else:
    from join210 import check as core

from locate210.audit import counts

full = "333D 555D 335T 553T 333B 555B 335B 553B 35X 53X LSX 333O 555O 335O 553O 335D 553D".split()
trimmed = "00 01 0S 10 11 1S 330 550 331B 331D 331O 331T 551B 551D 551O 551T".split()
assert set(full + trimmed + ["333T", "555T"]) == counts().keys()
grids = trimmed if mode.startswith("trim") else full


def cases():
    leaves = {}
    for path in sorted(folder.glob("*.gz")):
        cut, key = path.stem.split("-")
        assert cut in grids and key[0:3] in {
            "".join(d) for d in product("01", repeat=3)
        }
        assert key[3] in "0123" and key[4:] in ("", "N", "Y")
        assert key[3] != "0" or key[:3] in ("101", "111")
        leaves[cut, key] = path
    hits = {k: 0 for k in leaves}
    for cut in grids:
        sizes = [len(core.geometry(cut, z, 1, 0)[0][0]) for z in (0, 1)]
        assert min(sizes) >= 77 and max(sizes) <= 81
        assert (min(sizes) < 81) == (cut in trimmed)
        for q, h, p, a, b in product(
            range(4), range(2), range(2), (0, 1, 3, 5), (0, 1, 3, 5)
        ):
            candidates = [
                (cut, f"{q%2}{h}{p}{j}{s}")
                for j in (2, min(3, a))
                for s in ("", "Y" if b == 1 else "N")
            ]
            [(covered, key)] = [k for k in candidates if k in hits]
            hits[covered, key] += 1
    assert min(hits.values()) > 0 and sum(hits.values()) == 256 * len(grids)
    return leaves


def run():
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    records = {k: json.load(gzip.open(p)) for k, p in cases().items()}
    jobs = set()
    special = tests = 0
    for (cut, key), cert in records.items():
        for k, _ in cert:
            if k[0] == "p":
                req, flag = core.request(cut, k, key)
                jobs.add((req, flag))
                tests += 1
                special += flag
    jobs = sorted(jobs)
    print("files", len(records), "tests", tests, "special", special, flush=True)
    print("jobs", len(jobs), "special", sum(b for _, b in jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        prices = dict(zip(jobs, pool.map(core.compute_price, jobs, chunksize=4)))
    margins = []
    for (cut, key), cert in records.items():
        gap = core.check(cut, key, cert, prices, B)
        print(cut + "-" + key, gap, flush=True)
        margins.append(gap)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
