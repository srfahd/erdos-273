"""Maximize the combined prices for the small locations of 66."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.confirm import check, request, domain, tables, revised, cuts


def tags(cut):
    yield from "NAC"
    if cut[:3] in ("333", "555") and cut[-1] in "DT":
        return
    if (here / f"F-{cut}.gz").exists():
        yield "F"
        return
    for z in "35":
        if (here / f"{z}F-{cut}.gz").exists():
            yield z + "F"
        else:
            yield z + "x"
            yield z + "y"


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    if "--fast" in sys.argv:
        from loss0100.fast import task
    else:
        from loss0100.occupancy import task
    names = set()
    jobs = set()
    records = []
    for cut in sorted(cuts()):
        D = domain(cut)
        for tag in tags(cut):
            mode = tag if len(tag) == 1 else "F"
            name = tag + "-" + cut
            names.add(name)
            cert = json.load(gzip.open(here / (name + ".gz")))
            jobs.update(request(k, D, mode) for k, v in cert if k[0] == "p")
            records.append((cut, D, cert, mode, tag))
    assert {p.stem for p in here.glob("*.gz")} == names
    jobs = sorted(jobs)
    print("orders", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[3])) as pool:
        prices = dict(zip(jobs, pool.map(task, jobs, chunksize=4)))
    margins = [
        check(c, D, cert, B, prices, mode, tag) for c, D, cert, mode, tag in records
    ]
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
