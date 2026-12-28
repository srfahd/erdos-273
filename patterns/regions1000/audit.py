"""Enumerate all physical orientations and caps, and compare the two price rules."""

from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from regions1000.check import bounds
from regions1000.confirm import saving
from loss0100.confirm import key, regions
from collections import Counter
import gzip, json


def audit(here=here, word="0101000"):
    assert word in ("0101000", "0101103")
    checks = cases = 0
    for tag, d, z in product("NACF", range(801), range(2)):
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
                if z == 1 and x % 4 == a60:
                    s += 200
                if tag in "CF" and x % 4 == a100:
                    s += 40
                if z == 0 and tag in "ACF":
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

    counts = Counter()
    pending = Counter()
    for a, b, c, u, v, p in product(*(regions,) * 5, (0, 3)):
        cut = key(a, b, c, u, v, p)
        if cut is None:
            assert a == b == c and u == v == 8 - a
            cut = str(a) * 3 + ("D" if p == 0 else "T")
        for x, y, z, t in product((0, 3), regions, (0, 3), regions):
            tag = "N" if y else "A" if x else "C" if z else "F"
            if tag == "F" and not (here / f"F-{cut}.gz").exists():
                if (word == "0101000" and cut == "555T") or t == 1:
                    pending[cut, t] += 1
                    continue
                tag = "Z"
            counts[tag + "-" + cut] += 1
    assert sum(counts.values()) + sum(pending.values()) == 131072
    assert {t for c,t in pending if c == "555T"} == (set(regions) if word == "0101000" else {1})
    assert {t for c,t in pending if c != "555T"} == {1}
    leaves = {p.stem for p in here.glob("*.gz")}
    assert counts.keys() == leaves
    records = [(here / (name + ".txt")).read_text().splitlines() for name in ("replay", "confirm")]
    first, second = records
    assert first[-1] == second[-1] == "PASS"
    left, right = {}, {}
    total = Counter()
    for line in first[1:]:
        fields = line.split()
        if fields[0] not in leaves:
            continue
        name, size, n, tests, H, value = fields
        assert name not in left and int(size) == counts[name]
        left[name] = int(value)
        total.update(checks=int(n))
        cert = json.load(gzip.open(here / (name + ".gz")))
        stats = Counter(k[0] for k, v in cert)
        assert stats == {"p": int(tests), "H": int(H)}
        total.update(stats)
    for line in second:
        if line.startswith(word + " "):
            _, name, value = line.split()
            assert name not in right
            right[name] = int(value)
    assert left.keys() == leaves == right.keys()
    assert all(0 < left[k] <= right[k] <= left[k] + 3 for k in leaves)
    print("tuples checked", sum(counts.values()), "deferred", sum(pending.values()))
    if word == "0101000":
        print("deferred outside 555T with 126 in 1", sum(v for (c,t),v in pending.items() if c != "555T"))
    else:
        print("deferred F with 126 in 1", *sorted(c for c, t in pending))
    print("files checks tests H minimum1 minimum2")
    print(len(leaves), total["checks"], total["p"], total["H"], min(left.values()), min(right.values()))
    print("PASS")


if __name__ == "__main__":
    audit()
