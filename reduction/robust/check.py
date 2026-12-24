"""Exact early margin for the placement 127-15 of checks/margins-full.txt."""

import argparse
import os
import subprocess as sp
import sys
import tempfile
from fractions import Fraction as F
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILES = (
    (6786, 6924, (138, 173, 164, 147, 178), (180, 163, 160, 147, 166)),
    (7486, 8779, (164, 145, 152, 155, 173), (140, 169, 151, 147, 161)),
    (6795, 8604, (167, 179, 152, 150, 161), (149, 144, 143, 141, 180)),
    (6634, 7902, (169, 180, 140, 150, 161), (140, 138, 179, 146, 173)),
)
S = 2**57
C = (148, 149, 152, 147, 161)
EARLY = (11, 13, 17, 19, 23, 29, 31, 37)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=HERE.parents[1])
    opts = parser.parse_args()
    root = opts.root.resolve()
    sys.path.insert(0, str(root))
    from reduction.margin.model import Placement
    from reduction.margin.small import bound
    place = Placement(
        (0, 1, 0, 9, 2, 5, 6, 29, 22, 46, 2, 14, 8, 11, 10, 35),
        ((180, 17), (210, 28), (240, 3), (280, 278), (336, 26), (420, 386), (630, 53), (1008, 47)),
        ((96, 15), (108, 35), (100, 14), (196, 6)),
    )
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)

        def build(src):
            exe = tmp / src.stem
            sp.run([os.environ.get("CXX", "c++"), "-std=c++17", "-O3", "-ftrapv", src, "-o", exe], check=True)
            return exe

        prices, early = build(root / "reduction/margin/prices.cpp"), build(HERE / "early.cpp")
        phases = list(place.core) + [k for mr in place.full()[16:] for k in mr]
        raw = sp.check_output([prices], input=" ".join(map(str, phases)) + "\n", text=True)
        assert len(raw.strip().splitlines()) == 135
        records = []
        for x, y, a, b in PROFILES:
            for w, v, coeff in ((x, 9400, a), (y, 10000, b)):
                for value, baseline in zip(coeff, C):
                    w *= max(1, F(value, baseline))
                assert w <= v
            R = bound(place, (10000, 0, 10000, x, 10000, y))
            out = sp.check_output([early, *map(str, (x, y, *a, *b))], input=raw, text=True)
            costs = {}
            for line in out.splitlines():
                q, _, _, _, _, _, j, z = line.split()
                costs[int(q), int(j)] = F(int(z), S)
            assert len(costs) == 23
            records.append((R, costs))
            print("weights", x, y, "smooth", R, flush=True)

        def margin(rows):
            return max(R - sum(costs[q, j] for q, j in zip(EARLY, rows + (-1,) * 5)) for R, costs in records)

        take, worst = min((margin(r), r) for r in product(range(6), repeat=3))
        print("worst", worst, "through 37", take, float(take), flush=True)
        assert take > F(31, 1000)
        # Reuse the six-row evaluator for the invariant upper bound at 41..97.
        source = (root / "reduction/rows/grid.cpp").read_text()
        for old, new in (("10000, 0, 8700, 9784, 9570, 8708", "10000, 0, 10000, 9400, 10000, 10000"),
                         ("if (q >= 11) {", "if (q >= 41) {")):
            assert source.count(old) == 1
            source = source.replace(old, new)
        (tmp / "later.cpp").write_text(source)
        (tmp / "prices").write_text(raw)
        out = sp.check_output([build(tmp / "later.cpp")], cwd=tmp, text=True)
        _, a, _, b = out.splitlines()[-1].split()
        assert int(b) == S and len(out.splitlines()) == 14
        take -= F(int(a), S)
        print("through 97", take, float(take))
        assert take > F(1287, 100000)
        print("PASS 127-15 through 97")


if __name__ == "__main__":
    main()
