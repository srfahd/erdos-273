"""Verify the digit of 40 and price both possible restrictions in all remaining geometries."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from functools import lru_cache, cache
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210 import check as core
from more70.check import grids, leaves
from row270.sieve import histogram, A, J

cases = {"shared": (None, True), "without0": (0, False), "without1": (1, False)}


def expand(path):
    folder = path.parent.name
    cut, key = path.stem.split("-")
    bank = []
    for base in ("333T", "555T"):
        with gzip.open(
            here.parent / "private40" / base / folder / (base + "-" + key + ".gz")
        ) as f:
            bank.extend(k for k, v in json.load(f) if k[0] == "p")
    with gzip.open(path) as f:
        for k, v in json.load(f):
            if k[0] == "t":
                tag, index = k
                assert type(index) == int and 0 <= index < len(bank)
                k = bank[index]
            yield k, v


def start(note, update):
    global B
    core.tables(note)
    B = core.revised(note, update)


price = lru_cache(1200)(core.compute_price)


@lru_cache(240)
def shorter(job):
    (shape, caps, order, bands), flag = job
    widths, j = shape
    n = len(widths)
    assert 77 <= n <= 81 and j == 5 and widths == (widths[0],) * n and widths[0] >= 32
    part = ((16,) * n, j)
    assert histogram(part, A, J) == {
        k: v for k, v in histogram(shape, A, J).items() if k[0] >= 4
    }
    return core.compute_price(((part, caps, order, bands), flag))[40]


def verify(path):
    cut, key = path.stem.split("-")
    omit, shared = cases[path.parent.name]
    data = list(expand(path))
    jobs = {}
    tests = weight = total = full = 0
    for k, v in data:
        if k[0] != "p":
            continue
        job = core.request(cut, k, key, omit, shared)
        jobs[job] = price(job)
        tests += 1
        weight += v
        if k[1] == omit:
            q = int(key[0])
            hit = core.inside(q, k[2], k[3])
            assert hit == (tuple(k[1:4]) in core.positions(8, 2 * q))
            if hit:
                total += v * shorter(job)
                full += v * jobs[job][40]
    gap = core.check(cut, key, data, jobs, B, keep70=True, omit40=omit, shared40=shared)

    def bound(cost):
        return gap - (10**15 * cost + weight * core.S - 1) // (weight * core.S)

    return path.parent.name, path.stem, tests, gap, bound(total), bound(full)


def run():
    note, update = map(Path, sys.argv[1:3])
    workers = int(sys.argv[3])
    cuts = grids()
    keys = leaves()
    paths = []
    for name in cases:
        files = sorted((here / name).glob("*.gz"))
        assert {p.stem for p in files} == {g + "-" + k for g in cuts for k in keys}
        paths.extend(files)
    print(
        "files",
        len(paths),
        "combinations",
        sum(cuts.values()) * sum(keys.values()),
        flush=True,
    )
    minima = {}
    tests = 0
    with ProcessPoolExecutor(
        max_workers=workers, initializer=start, initargs=(note, update)
    ) as pool:
        for row in pool.map(verify, paths, chunksize=14):
            name, stamp, num, gap, floor, full = row
            print(*row, flush=True)
            assert floor > 0
            minima[name] = min(minima.get(name, floor), floor)
            tests += num
    print("tests", tests)
    for name in cases:
        print("minimum", name, minima[name])
    print("PASS")


if __name__ == "__main__":
    run()
