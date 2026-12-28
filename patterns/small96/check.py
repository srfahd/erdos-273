"""Test the assumption of a large placement of 96 or 108."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210 import check as core
from more70.check import leaves

modulus = 108 if "--108" in sys.argv else 96
if modulus == 108:
    here = here / "large108"


def files(cut):
    entries = sorted((here / cut).glob("*.gz"))
    assert {path.stem for path in entries} == {f"{cut}-{k}" for k in leaves()}
    return entries


def start(note, update):
    global B
    core.tables(note)
    B = core.revised(note, update)


def test(path):
    cut, key = path.stem.split("-")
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
        large96=modulus == 96,
        large108=modulus == 108,
    )
    assert gap > 0
    return tests, gap


def run():
    note, update = map(Path, sys.argv[1:3])
    start(note, update)
    cut = sys.argv[3]
    assert cut in ("35X", "53X", "0S", "10", "11", "1S")
    print(f"conditional on {modulus} in transformed region 0 or 1", flush=True)
    tests = 0
    gaps = {}
    for path in files(cut):
        n, gap = test(path)
        print(path.stem, n, gap, flush=True)
        tests += n
        gaps[path.stem] = gap
    print("tests", tests, "minimum", min(gaps, key=gaps.get), min(gaps.values()))
    print("PASS")


if __name__ == "__main__":
    run()
