"""Reprice fixed comparisons at two other words. A negative margin decides no case."""

from collections import Counter
from fractions import Fraction as Q
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from lift270.confirm import S, request, task, positions


def entries(folder):
    lines = (folder / "confirm.txt").read_text().splitlines()
    assert lines[-1] == "PASS"
    for line in lines[1:-2]:
        name, floor = line.split()
        if folder == here or name.endswith("-111EJ"):
            yield name, int(floor), json.load(gzip.open(folder / (name + ".gz")))


def changes(cut, cert):
    amounts = Counter()
    norm = 0
    for k, v in cert:
        if k[0] != "p":
            continue
        prices = task(request(cut, k, "111EJ"))
        norm += v
        for m in (66, 88, 198):
            amounts[m, tuple(k[1:4])] += v * prices[m]

    def value(m, period, residue):
        return Q(sum(amounts[m, p] for p in positions(period, residue)), norm * S)

    # In transformed coordinates, regions 0 and 1 are 0 and 4 mod 6.
    # A small 88 pays only at depth one, so all four odd residues agree.
    assert len({value(88, 8, i) for i in (1, 3, 5, 7)}) == 1
    return (
        value(66, 6, 4) - value(66, 6, 0),
        value(88, 8, 1) - value(88, 8, 0),
        value(198, 6, 4) - value(198, 6, 0),
    )


if __name__ == "__main__":
    print("leaf original upper0101100 upper0101103 upper0101100_198R1 upper0101103_198R1")
    for folder in (here.parent / "lift270", here):
        for name, floor, cert in entries(folder):
            cut = "333T" if folder == here else name.split("-")[0]
            x, y, z = changes(cut, cert)
            # Original normalized margin times 10^15 is in [floor, floor+1).
            bounds = [floor + 1 - ((x + t) * 10**15 // 1) for t in (0, y, z, y + z)]
            assert max(bounds) < 0
            print(name, floor, *bounds, flush=True)
