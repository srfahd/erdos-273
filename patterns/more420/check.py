"""Nested-event comparison for each of the 33 additional grids."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from more70.check import grids, leaves

sys.path[:0] = [str(here.parent / "third420"), str(here.parent)]
from third420 import check as core
from functools import cache


@cache
def orders(key):
    root = here.parent / "third420"
    bank = []
    for f in (root / f"333T-{key}.gz", root / "555T" / f"555T-{key}.gz"):
        with gzip.open(f) as stream:
            bank.extend(k for k, v in json.load(stream) if k[0] == "p")
    return bank


def expand(path):
    bank = orders(path.stem.split("-")[1])
    cert = []
    with gzip.open(path) as stream:
        for k, v in json.load(stream):
            if k[0] == "t":
                _, idx = k
                assert type(idx) == int and 0 <= idx < len(bank)
                k = bank[idx]
            else:
                assert k[0] in ("D", "H", "eq", "p")
            cert.append((k, v))
    return cert


def files():
    paths = sorted((here / "cert").glob("*.gz"))
    expected = {f"{cut}-{key}" for cut in grids() for key in leaves()}
    assert len(paths) == len(expected) and {p.stem for p in paths} == expected
    return paths


def run():
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    paths = files()
    records = {path.stem: expand(path) for path in paths}
    jobs = set()
    counts = Counter()
    for name, cert in records.items():
        cut, key = name.split("-")
        for k, v in cert:
            if k[0] != "p":
                continue
            req, flag = core.request(cut, k, key)
            jobs.add((req, flag))
            counts[flag] += 1
    jobs = sorted(jobs)
    print(
        "files",
        len(records),
        "tests",
        sum(counts.values()),
        "nested",
        counts[2],
        flush=True,
    )
    print("jobs", len(jobs), "nested", sum(flag == 2 for req, flag in jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(core.compute_price, jobs, chunksize=4)))
    margins = {}
    for name, cert in records.items():
        cut, key = name.split("-")
        gap = core.check(cut, key, cert, prices, B)
        print(name, gap, flush=True)
        margins[name] = gap
    print("minimum", min(margins, key=margins.get), min(margins.values()))
    print("PASS")


if __name__ == "__main__":
    run()
