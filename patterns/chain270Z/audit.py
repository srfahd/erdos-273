"""Audit the prefix inequalities, partition of assignments and transcripts."""

from collections import Counter
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import key, regions
from chain270Z.bands import saving


def grids():
    counts = Counter()
    for c in product(*(regions,) * 5, (0, 3)):
        cut = key(*c)
        if cut is None:
            cut = str(c[0]) * 3 + ("T" if c[-1] else "D")
        counts[cut] += 1
    assert len(counts) == 35 and sum(counts.values()) == 2048
    return counts


def frontier(root=here):
    counts = grids()
    free = {c: set(map("".join, product("01", repeat=3))) for c in counts}
    for path in sorted(root.glob("*.gz")):
        cut, tag = path.stem.split("-")
        assert len(tag) == 3 and tag[1] in "01" and set(tag) <= set("01J")
        for t in product(*("01" if x == "J" else x for x in tag)):
            free[cut].remove("".join(t))
    return counts, free


def totals(counts, free):
    left = Counter()
    for c, n in sorted(counts.items()):
        print(c, n, *sorted(free[c]))
        for tag in free[c]:
            left[tag] += n
    print("remaining", sorted(left.items()), "total", sum(left.values()))
    return dict(left)


def compare(root=here):
    files = {}
    for path in sorted(root.glob("*.gz")):
        with gzip.open(path) as f:
            cert = json.load(f)
        files[path.stem] = sum(k[0] == "p" for k, _ in cert)
    results = []
    for name in ("replay", "confirm"):
        lines = (root / (name + ".txt")).read_text().splitlines()
        assert lines[0].split()[:2] == ["files", str(len(files))]
        assert lines[-1] == "PASS"
        rows = [line.split() for line in lines[1:-2]]
        assert len(rows) == len(files)
        assert {k: int(n) for k, n, _ in rows} == files
        floors = {k: int(x) for k, _, x in rows}
        assert lines[-2] == "minimum " + str(min(floors.values()))
        results.append(floors)
    a, b = results
    assert all(0 < a[k] <= b[k] <= a[k] + 10 for k in files)
    print("files tests minima", len(files), sum(files.values()), min(a.values()), min(b.values()))


def audit_bands():
    # Test the binary prefixes of all upper rectangles directly.
    # Row counts are the inner 27 and all n. The width is in quarters.
    checks = 0
    for z, n, addr, d in product((0, 1), range(77, 82), (0, 1), range(801)):
        (I, O), (u, w) = saving(d, z, addr, n)
        assert I[2] == I[3] and O[2] == O[3]
        marked = n - 72 if addr == z else 0
        for rows, pure in ((27, u), (n, w)):
            rank = [(1000 - d) * (27 * a + (rows - 27) * b)
                    for a, b in zip(I, O)]
            for k, j in ((4, 0), (2, 1), (1, 2)):
                charged = sum((rank[2], rank[1], rank[0], rank[0])[:k])
                assert charged == rows * k * (1000 - d) * pure[j]
                assert charged.denominator == 1
                for s, h in product((0, 1), repeat=2):
                    raw = [200 + 8 + 240 * (z == 0) + 200 * (q == 0)
                           + 200 * (z == 0 and q % 2 == s) + 40 * (q % 2 == h)
                           for q in range(4)]
                    r = marked if rows == n else 0
                    physical = sum(count * sum(sorted(max(0, min(800, a + shift) - d)
                                                      for a in raw)[:k])
                                   for count, shift in ((rows - r, 0), (r, 200)))
                    assert charged.numerator <= physical
                    checks += 1
    print("prefix inequalities", checks)


if __name__ == "__main__":
    counts, free = frontier()
    assert totals(counts, free) == {"000": 1640, "010": 734, "100": 331, "101": 600}
    compare()
    audit_bands()
    print("PASS")
