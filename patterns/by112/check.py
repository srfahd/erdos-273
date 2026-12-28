"""Full comparison on a prescribed grid using the excluded digits."""

from pathlib import Path
import gzip, json, sys
from itertools import product
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210 import check as core
from more70.check import grids, leaves

large192 = "--large192" in sys.argv
large256 = "--large256" in sys.argv
zero192 = "--zero192" in sys.argv
flags = [
    flag for flag in ("large192", "zero192", "large256") if "--" + flag in sys.argv
]
assert len(flags) <= 1
if flags:
    here = here.parent / flags[0]


def files(cut, root=here):
    extended = {f"{x}{y}{z}O" for x in "35" for y in "35" for z in "0135"}
    if flags:
        assert cut in extended
    else:
        assert cut in set(grids()) | {"333T", "555T"} | {
            c[:-1] + t for c in extended for t in "ODTUVW"
        }
    entries = sorted((root / cut).glob("*.gz"))
    counts = Counter()
    for path in entries:
        tag, key, *extra = path.stem.split("-")
        assert tag == cut
        for args in product("LS", repeat=3):
            if all(p is None or p == a for p, a in zip(parities(extra), args)):
                counts[key, args] += 1
    assert counts == Counter(
        (k, args) for k in leaves() for args in product("LS", repeat=3)
    )
    return entries


def parities(extra):
    (code,) = extra or ["A"]
    assert 1 <= len(code) <= 3 and all(u in "ALS" for u in code)
    return tuple(None if u == "A" else u for u in code.ljust(3, "A"))


def start(note, update):
    global B
    core.tables(note)
    B = core.revised(note, update)


def test(path, outside96=False):
    cut, key, *restricted = path.stem.split("-")
    parity, parity352, parity448 = parities(restricted)
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = 0
    for k, v in cert:
        if k[0] != "p":
            continue
        req = core.request(cut, k, key)
        if req not in jobs:
            jobs[req] = core.compute_price(req)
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
        parity352=parity352,
        parity448=parity448,
        outside96=outside96,
        large192=large192,
        large256=large256,
        zero192=zero192,
    )
    assert gap > 0
    return tests, gap


def run(root=here, outside96=False):
    note, update = map(Path, sys.argv[1:3])
    start(note, update)
    cut = sys.argv[3]
    if flags:
        assert not outside96
    if large256:
        print("conditional on 256 on the large parity", flush=True)
    if zero192:
        print("conditional on 192 in transformed region 0", flush=True)
    if large192:
        print("conditional on 192 in transformed region 0 or 1", flush=True)
    if outside96:
        assert cut in ("330", "550")
        print(
            "conditional on 96 outside transformed region", 8 - int(cut[0]), flush=True
        )
    tests = 0
    gaps = {}
    for path in files(cut, root):
        n, gap = test(path, outside96)
        print(path.stem, n, gap, flush=True)
        tests += n
        gaps[path.stem] = gap
    print("tests", tests, "minimum", min(gaps, key=gaps.get), min(gaps.values()))
    print("PASS")


if __name__ == "__main__":
    run()
