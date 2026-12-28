"""Partial omission in region 0 for each of the 33 additional grids."""

from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210 import check as core


def grids():
    counts = Counter()
    for x, y, z, d, e, t in product(*([(0, 1, 3, 5)] * 5 + [(0, 3)])):
        if y < 2:
            cut = str(y) + (str(z) if z < 2 else "S")
        elif x < 2:
            cut = "LSX"
        elif x != y:
            cut = f"{x}{y}X"
        else:
            cut = f"{x}{y}{z}"
            if z != 0:
                cut += (
                    "B" if d != 8 - x else "O" if e != 8 - x else "D" if t == 0 else "T"
                )
        counts[cut] += 1
    assert len(counts) == 35 and sum(counts.values()) == 2048
    for done in ("333T", "555T"):
        assert counts.pop(done) == 1
    return counts


def leaves():
    labels = Counter()
    for q28, q40, h60, h100, a, b in product(
        range(2), range(4), range(2), range(2), (0, 1, 3, 5), (0, 1, 3, 5)
    ):
        k = f"{q40%2 ^ q28}{h60 ^ q28}{h100 ^ q28}"
        if k in ("101", "111"):
            k += str(min(b, 3))
            if b == 0:
                k += "Y" if a == 1 else "N"
        else:
            k += "2"
        labels[k] += 1
    assert len(labels) == 14 and sum(labels.values()) == 512
    return labels


def start(note, update):
    global B
    core.tables(note)
    B = core.revised(note, update)


def expand(path):
    key = path.stem.split("-")[1]
    root = here.parent / "half70"
    bank = []
    for f in (root / f"333T-{key}.gz", root / "555T" / f"555T-{key}.gz"):
        with gzip.open(f) as stream:
            bank.extend(k for k, v in json.load(stream) if k[0] == "p")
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


def test(path):
    cut, key = path.stem.split("-")
    cert = expand(path)
    jobs = {}
    tests = 0
    weight = cost = 0
    for k, v in cert:
        if k[0] != "p":
            continue
        pos = tuple(k[1:4])
        z, l, u = pos
        job = core.request(cut, k, key)
        if job not in jobs:
            jobs[job] = core.compute_price(job)
        tests += 1
        weight += v
        # The 70 charge survives on every test meeting the half opposite 28.
        if z == 0:
            keep = pos in core.positions(4, 2)
            assert keep == (l == 1 or u % 2 == 1)
            if keep:
                cost += v * jobs[job][70]
    floor = core.check(cut, key, cert, jobs, B)
    den = weight * core.S
    gap = floor + (-cost * 10**15 // den)
    assert gap > 0, (path.stem, gap)
    return tests, floor, gap


def run():
    note, update = map(Path, sys.argv[1:3])
    workers = int(sys.argv[3])
    counts = grids()
    labels = leaves()
    truncated = "--rows" in sys.argv
    cuts = sorted(
        c
        for c in counts
        if (min(len(core.geometry(c, z, 1, 0)[0][0]) for z in (0, 1)) < 81) == truncated
    )
    assert len(cuts) == (16 if truncated else 17)
    folder = here / ("rows" if truncated else "full")
    files = sorted(folder.glob("*.gz"))
    assert {p.stem for p in files} == {f"{c}-{k}" for c in cuts for k in labels}
    print(
        "grids",
        len(cuts),
        "placements",
        sum(counts[c] for c in cuts) * sum(labels.values()),
        "files",
        len(files),
        flush=True,
    )
    total = 0
    gaps = {}
    with ProcessPoolExecutor(
        max_workers=workers, initializer=start, initargs=(note, update)
    ) as pool:
        for path, (n, floor, gap) in zip(files, pool.map(test, files)):
            print(path.stem, n, floor, gap, flush=True)
            total += n
            gaps[path.stem] = gap
    print("tests", total, "minimum", min(gaps, key=gaps.get), min(gaps.values()))
    print("PASS")


if __name__ == "__main__":
    run()
