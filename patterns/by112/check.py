"""Full comparison on a prescribed grid using the excluded digits."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210 import check as core
from more70.check import grids, leaves


def files(cut, root=here):
    assert cut in set(grids()) | {"333T", "555T"}
    entries = sorted((root / cut).glob("*.gz"))
    names = {path.stem for path in entries}
    for key in leaves():
        tag = f"{cut}-{key}"
        if tag in names:
            names.remove(tag)
        else:
            assert {tag + "-L", tag + "-S"} <= names
            names.difference_update((tag + "-L", tag + "-S"))
    assert not names
    return entries


def start(note, update):
    global B
    core.tables(note)
    B = core.revised(note, update)


def test(path, outside96=False):
    cut, key, *restricted = path.stem.split("-")
    (parity,) = restricted or [None]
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
        outside96=outside96,
    )
    assert gap > 0
    return tests, gap


def run(root=here, outside96=False):
    note, update = map(Path, sys.argv[1:3])
    start(note, update)
    cut = sys.argv[3]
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
