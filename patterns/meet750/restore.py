"""Reprice the twelve fixed comparisons with 88 present on both progressions."""

from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from meet750.confirm import domain, request, cases
from col88.confirm import S

if "--fast" in sys.argv:
    from loss0100.fast import task
else:
    from loss0100.occupancy import task


def run():
    assert set(sys.argv[1:]) <= {"--fast"}
    lines = (here / "confirm.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    margins = {}
    for line in lines[1:-2]:
        word, name, bound = line.split()
        assert word == "0100000" and int(bound) > 0 and name not in margins
        margins[name] = int(bound)
    assert margins.keys() == {p.stem for p in here.glob("*.gz")}
    highs = {}
    print("case lower upper")
    for cut, suffix, _ in cases():
        name = f"{cut}-{suffix}"
        D = domain(cut)
        units = cost = 0
        for key, weight in json.load(gzip.open(here / (name + ".gz"))):
            if key[0] != "p":
                continue
            assert type(weight) == int and weight > 0
            units += weight
            if key[1] == 1:
                cost += weight * task(request(suffix, key, D, "F"))[88]
        assert cost >= 0 and units > 0
        lower = margins[name] + (-cost * 10**15) // (S * units)
        upper = margins[name] - (cost * 10**15) // (S * units)
        assert lower <= upper <= lower + 1
        print(name, lower, upper, flush=True)
        highs[name] = upper
    assert highs.keys() == margins.keys()
    print(
        "files",
        len(highs),
        "negative",
        sum(v < 0 for v in highs.values()),
        "max upper",
        max(highs.values()),
    )


if __name__ == "__main__":
    run()
