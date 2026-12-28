"""Simultaneous deletions in the small regions for four grids."""

from pathlib import Path
from itertools import product
from collections import Counter
from functools import lru_cache
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210 import check as core
from more70.check import leaves


def split352(path):
    suffix = path.stem.split("-")[-1]
    if suffix[:-1] in ("L5", "L5D") and suffix[-1] in "LS":
        return suffix[-1]


def decode(path):
    base, pair, key, *rest = path.stem.split("-")
    assert base in ("0S", "10", "11", "1S") and pair in ("33", "55", "35", "53")
    assert key in leaves() or key in ("1012", "1112")
    (extra,) = rest or ["A"]
    if split352(path):
        extra = extra[:-1]
    assert extra[0] in "ALS" and extra[1:] in ("", "J", "O", "3", "5", "3D", "5D")
    return pair + extra[1:] + "-" + base, key, None if extra[0] == "A" else extra[0]


def files(pair):
    assert pair in ("33", "55", "35", "53")
    paths = sorted((here / pair).glob("*.gz"))
    assigned = Counter()
    for path in paths:
        cut, key, parity = decode(path)
        q, g = cut.split("-")
        assert q[:2] == pair
        assigned[g, key, parity, q[2:], split352(path)] += 1
    assert len(assigned) == len(paths)
    locations = (0, 1, 3, 5)
    hits = Counter()
    for g in ("0S", "10", "11", "1S"):
        places = [
            (z, t)
            for z, t in product(locations, ("L", "S"))
            if pair[0] == pair[1] or z != int(pair[1]) or g in ("10", "0S") or t == "L"
        ]
        for orient, a, b, p, f, (e, t) in product(
            product(range(2), repeat=3),
            locations,
            locations,
            ("L", "S"),
            ("L", "S"),
            places,
        ):
            prefix = "".join(map(str, orient))
            suffixes = ("", "Y" if a == 1 else "N")
            restrictions = ["", "J" if e < 2 else str(e)]
            if e != int(pair[1]):
                restrictions.append("O")
            if e >= 3 and t == "L":
                restrictions.append(str(e) + "D")
            options = [
                (g, prefix + str(j) + y, flag, r, flag352)
                for j in (2, min(3, b))
                for y in suffixes
                for flag in (None, p)
                for r in restrictions
                for flag352 in (None, f)
            ]
            [option] = [option for option in options if option in assigned]
            hits[option] += 1
    assert set(hits) == set(assigned)
    assert sum(hits.values()) == 512 * {"33": 32, "55": 32, "35": 30, "53": 30}[pair]
    return paths


price = lru_cache(1200)(core.compute_price)


def start(note, update):
    global B
    core.tables(note)
    B = core.revised(note, update)


def test(path):
    cut, key, parity = decode(path)
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = 0
    for k, v in cert:
        if k[0] != "p":
            continue
        req = core.request(cut, k, key)
        if req not in jobs:
            jobs[req] = price(req)
        tests += 1
    gap = core.check(
        cut,
        key,
        cert,
        jobs,
        B,
        keep70=True,
        boost=True,
        parity112=parity,
        parity352=split352(path),
    )
    assert gap > 0
    return tests, gap


def run():
    note, update = map(Path, sys.argv[1:3])
    start(note, update)
    pair = sys.argv[3]
    paths = files(pair)
    print("files", len(paths), "pair", pair, flush=True)
    tests = 0
    gaps = {}
    for path in paths:
        n, gap = test(path)
        print(path.stem, n, gap, flush=True)
        tests += n
        gaps[path.stem] = gap
    print("tests", tests, "minimum", min(gaps, key=gaps.get), min(gaps.values()))
    print("PASS")


if __name__ == "__main__":
    run()
