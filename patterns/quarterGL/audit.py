"""Test all files, mixed strip inequalities and joint prefixes independently."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from loss0100.confirm import key, regions
from columns1100.confirm import domain
from quarterGL.bands import saving
from quarterGL.factors import factors


def inventory():
    counts = Counter()
    for c in product(*(regions,) * 5, (0, 3)):
        cut = key(*c)
        if cut is None:
            cut = str(c[0]) * 3 + ("T" if c[-1] else "D")
        for z in regions:
            counts[cut + ("-0" if z == 0 else "-N")] += 1
    assert len(counts) == 70 and sum(counts.values()) == 8192
    assert set(counts) == {p.stem for p in here.glob("*.gz")}
    print("files placements", len(counts), sum(counts.values()))
    return counts


def compare(counts):
    sizes = {}
    seen = set()
    for name in sorted(counts):
        cert = json.load(gzip.open(here / (name + ".gz")))
        sizes[name] = sum(k[0] == "p" for k, _ in cert)
        cut, tag = name.split("-")
        grid = domain(cut)
        for k, _ in cert:
            if k[0] == "p" and k[1] < 2:
                z = k[1]
                widths, power = grid[z][0]
                assert set(widths) == {128} and power == 5
                seen.add((tuple(k[3:6]), z, 0 if tag == "0" else -1, len(widths)))
    results = []
    for stem in ("replay", "confirm"):
        lines = (here / (stem + ".txt")).read_text().splitlines()
        assert lines[0].split()[:2] == ["files", str(len(sizes))]
        assert lines[-1] == "PASS"
        rows = [line.split() for line in lines[1:-2]]
        assert len(rows) == len(sizes)
        assert {k: int(n) for k, n, _ in rows} == sizes
        floors = {k: int(x) for k, _, x in rows}
        assert lines[-2] == "minimum " + str(min(floors.values()))
        results.append(floors)
    a, b = results
    assert all(0 < a[k] <= b[k] <= a[k] + 10 for k in sizes)
    print("tests minima", sum(sizes.values()), min(a.values()), min(b.values()))
    return seen


def physical(caps, z, addr, mark, q, h, k):
    d, j, l = caps
    five = 208 + 240*(z == 0) + 200*(q == 1) + 40*(q%2 == k)
    five += 200*(z == 1 and q%2 == h) + 200*(mark and z == addr)
    seven = z + (q%2 == 0) + (z == 1 and mark)
    alpha = [1-Q(1000, p*(1000-c)) for p, c in zip((5, 7, 11), caps)]
    v, w, t = [1-a for a in alpha]
    U = 1-Q(max(0, min(800, five)-d), 1000-d)
    V = 1-Q(max(0, 1000*seven-7*j), 7000-7*j)
    W = 1-Q(max(0, 1000*(1+z)-11*l), 11000-11*l)
    target = seven + (0 if q == 1 else 2-z)
    Y = 1-Q(max(0, 1000*target-7*j), 7000-7*j)
    outside = 3 if z == 1 and q%2 != h else 2
    M = min(U, outside*v)
    res = {"pure": (U*Y + M*(V-Y))*W, "discount": 1-U}
    for a, b, c in product(range(2), repeat=3):
        mass = v*w
        if not a:
            mass = (U-v)*w
        if not b:
            mass = v*(V-w) if a else (U-v)*(Y-w)+(M-v)*(V-Y)
        mass *= t if c else W-t
        usual = (v if a else 1-v)*(w if b else 1-w)*(t if c else 1-t)
        if usual:
            res[a, b, c] = mass/usual
        else:
            assert mass == 0
    return res


def audit(rows):
    checks = Counter()
    for caps, z, addr, n in rows:
        W, pure = factors(caps, z, addr, n)
        D, _ = saving(caps[0], z, addr, n)
        assert 77 <= n <= 81
        for h, k in product(range(2), repeat=2):
            physical_rows = [[physical(caps, z, addr, u, q, h, k) for q in range(4)]
                             for u in range(2)]
            for label in physical_rows[0][0]:
                cost = label != "discount"
                free, marked = [sorted((p[label] for p in row), reverse=cost)
                                for row in physical_rows]
                assert all(x >= y if cost else x <= y for x, y in zip(free, marked))
                for size in (27, n):
                    affected = 0 if size == 27 else n - (54 if z else 72)
                    if label != "pure":
                        first, second = D if not cost else W[label]
                        assert first[2] == first[3] and second[2] == second[3]
                        bound = [(27*a+(size-27)*b) for a, b in zip(first, second)]
                    for m, i in ((1, 2), (2, 1), (4, 0)):
                        exact = (size-affected)*sum(free[:m]) + affected*sum(marked[:m])
                        if label == "pure":
                            assert pure[int(size == n)][i] * size*m >= exact
                            checks["pure"] += 1
                        else:
                            total = sum((bound[2], bound[1], bound[0], bound[0])[:m])
                            assert total >= exact if cost else total <= exact
                            checks["high" if cost else "mixed"] += 1
    print("distinct factors", len(rows))
    print("prefix inequalities", sorted(checks.items()))


if __name__ == "__main__":
    audit(compare(inventory()))
    print("PASS")
