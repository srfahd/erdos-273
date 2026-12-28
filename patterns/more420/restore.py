"""Restore every omitted charge of 70 in both families of comparisons."""

from functools import cache
import gzip, json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from more420.projections import other_scores
from join210 import check as ordinary


@cache
def price(req):
    assert not req[1]
    return ordinary.compute_price(req)[70]


def restored(name, m, cert, all_tests):
    W = 0
    C = 0
    cut, key = name.split("-")
    for k, v in cert:
        if k[0] != "p":
            continue
        W += v
        z, l, u = k[1:4]
        if z != 0 or not (all_tests or l > 1 and u % 2 == 0):
            continue
        C += v * price(ordinary.request(cut, k, key))
    assert m > 0 and W > 0 and C >= 0
    return m + (-C * 10**15 // (W * ordinary.S))


def shared_scores():
    root = here.parent
    for folder in (
        root / "join210",
        root / "join210" / "555T",
        root / "more210" / "shared",
        root / "more210" / "trimshared",
    ):
        lines = (folder / "replay.txt").read_text().splitlines()
        assert lines[-1] == "PASS"
        skip = 2 if folder.name.endswith("shared") else 1
        data = {name: int(m) for name, m in (line.split() for line in lines[skip:-2])}
        assert data.keys() == {p.stem for p in folder.glob("*.gz")}
        for name, value in data.items():
            yield name, value, json.load(gzip.open(folder / (name + ".gz")))


def run():
    partial = {name: restored(name, m, cert, False) for name, m, cert in other_scores()}
    complete = {
        name: restored(name, m, cert, True) for name, m, cert in shared_scores()
    }
    assert len(partial) == 490 and len(complete) == 391
    used = set()
    count = 0
    print("orientation partial full")
    for name in sorted(partial):
        cut, key = name.split("-")
        coarse = (
            f"{cut}-1012" if key[:3] == "101" and cut not in ("333T", "555T") else name
        )
        used.add(coarse)
        a, b = partial[name], complete[coarse]
        if max(a, b) > 0:
            print(name, a, b)
            count += 1
    assert used == complete.keys()
    print("excluded", count)
    print("PASS")


def excluded():
    """Read the positive cases after replaying this script."""
    lines = (here / "restore.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    entries = set()
    for line in lines[1:-2]:
        tag, a, b = line.split()
        assert max(int(a), int(b)) > 0 and tag not in entries
        entries.add(tag)
    assert lines[-2] == f"excluded {len(entries)}"
    return entries


if __name__ == "__main__":
    run()
