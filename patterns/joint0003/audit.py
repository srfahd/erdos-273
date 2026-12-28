"""Enumerate all physical orientations and caps, and compare the two price rules."""

from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from joint0003.check import bounds
from joint0003.confirm import saving
from agree.frontier import compare


def audit():
    checks = cases = 0
    for tag, d, z in product("JNSABCF", range(801), range(2)):
        edge, low = bounds(tag, z, d)
        assert (edge, low, low, low) == saving(d, z, tag)

        def units(x):
            y = 2 * (1000 - d) * x
            assert y.denominator == 1
            return int(y)

        outer, inner = map(units, (edge, low))
        assert 0 <= inner <= outer <= 2 * (800 - d)
        totals = []
        for a40, a60, a100 in product(range(1, 8, 2), range(1, 4, 2), range(1, 4, 2)):
            values = []
            for x in range(1, 16, 2):
                s = 200
                if z == 0:
                    s += 200
                if x % 8 == a40:
                    s += 200
                if z == 0 and x % 4 == a60:
                    s += 200
                if tag in "BCF" and x % 4 == a100:
                    s += 40
                if z == 0 and tag in "SABCF":
                    s += 40
                if tag == "F":
                    s += 8
                values.append(2 * max(0, min(s, 800) - d))
            totals.append(sum(values))
            ordered = sorted(values)
            target = [inner] * 4 + [outer] * 4
            # Initial segments in order of decreasing binary rank.
            for size in (1, 2, 4, 8):
                assert sum(ordered[:size]) >= sum(target[:size])
                checks += 1
            # Physical binary cylinders of depths one through four.
            for v in range(1, 5):
                for residue in range(2 ** (v - 1)):
                    row = values[residue :: 2 ** (v - 1)]
                    assert sum(row) >= (sum(target) if v == 1 else inner * len(row))
                    checks += 1
            cases += 1
        assert min(totals) == 4 * (inner + outer)
    print("placements and caps", cases, "tests", checks)
    print("folder files checks tests H D eq minimum1 minimum2")
    compare("joint0003", 32768)
    old = (here.parent / "agree/frontier.txt").read_text().splitlines()
    words = set(next(s for s in old if s.startswith("remaining ")).split()[2:])
    assert len(words) == 9
    words.remove("0100003")
    assert all(w[4] == "1" for w in words if w[-1] == "3")
    print("remaining", len(words), *sorted(words))
    print("PASS")


if __name__ == "__main__":
    audit()
