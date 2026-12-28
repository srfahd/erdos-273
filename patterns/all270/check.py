"""The remaining regional comparisons on 0101000 and 0101103, placement F, 126 in region 1."""

from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from row270.check import (
    regions,
    domain,
    check,
    request,
    tables,
    revised,
    task,
    accelerate,
)

grids = "330 331T 333D 333O 333T 335D 335T 35X 53X 550 551D 551T 553D 553O 553T 555D 555O".split()


def records(here=here, word="0101000"):
    assert word in ("0101000", "0101103")
    survivor = (0, 0, 0) if word == "0101000" else (1, 0, 0)
    cuts = grids if word == "0101000" else sorted(
        p.stem[2:] for p in (here.parent / "regions1103").glob("Z-*.gz")
    )
    open_cases = {c: set(product(regions, regions, (0, 1))) for c in cuts}
    for path in sorted(here.glob("*.gz")):
        cut, tag = path.stem.split("-")
        fixed, k, r = tag
        assert fixed in "01S" and k in "01SJX" and r in "01J"
        h = int(r) if r != "J" else 2
        addr = {"0": 0, "1": 1, "S": 3, "J": 4, "X": 5}[k]
        x = (3, 5) if fixed == "S" else (int(fixed),)
        y = {0: (0,), 1: (1,), 3: (3, 5), 4: regions, 5: (1, 3, 5)}[addr]
        for point in product(x, y, (0, 1) if h == 2 else (h,)):
            open_cases[cut].remove(point)
        yield cut, domain(cut), json.load(gzip.open(path)), h, addr, fixed
    remaining = []
    for c, space in open_cases.items():
        assert space in (set(), {survivor}), (c, space)
        if space:
            remaining.append(c)
    print("open only at", "".join(map(str, survivor)), len(remaining), *remaining)


def run(here=here, word="0101000"):
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    workers = int(sys.argv[3])
    assert workers >= 1 and sys.argv[4:] in ([], ["--fast"], ["--signed"])
    func = task
    if "--fast" in sys.argv:
        func = accelerate
    elif "--signed" in sys.argv:
        from all270.signed import task as func
    cases = list(records(here, word))
    jobs = sorted(
        {
            request(k, D, h, addr)
            for c, D, cert, h, addr, f in cases
            for k, v in cert
            if k[0] == "p"
        }
    )
    print(
        "files",
        len(cases),
        "orders",
        len(jobs),
        "tests",
        sum(k[0] == "p" for c, D, cert, h, addr, f in cases for k, v in cert),
        flush=True,
    )
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(func, jobs, chunksize=8)))
    margins = [
        check(word, c, D, cert, B, prices, h, addr, f, fixed126=True)
        for c, D, cert, h, addr, f in cases
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
