"""The remaining 355T comparison, using the binary address of 112."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / "by112"))
import check as verifier
from full331.audit import entry, audit
from join210.audit import lengths, mean

core = verifier.core


def addresses():
    # Normalization of the four even octants. Transformed residues are x = 2q.
    # This permutation acts only on the binary coordinate.
    for q0 in range(0, 8, 2):

        def perm(x):
            return x ^ (2 * q0) if x % 4 == 0 else x

        assert perm(2 * q0) == 0
        for x in range(16):
            y = perm(x)
            assert perm(y) == x and y % 4 == x % 4
            assert y == x or x % 4 == 0
            assert (x % 8 == 2) == (y % 8 == 2)
            for w in range(16):
                for a in range(1, 5):
                    assert ((x - w) % 2**a == 0) == ((y - perm(w)) % 2**a == 0)

    assert list(core.mixed).count(112) == 1
    assert 112 not in core.retained("355T")
    # Price 112 in isolation at each quarter. Both large regions use a single address.
    for mode, quarters in (("E", (0,)), ("F", (1, 3))):
        for h in range(4):
            prices = Counter()
            for z, l, u in product((0, 1), (1, 2, 3), range(4)):
                if u < 2 ** (l - 1):
                    prices[(z, l, u), 112] = 1 + (l == 3 and u == h)
            total = core.low("355T", "1110Y", prices, Counter(), parity112=mode)
            assert total * core.S == 6 + 2 * (h in quarters)


def expanded(z, level, arm, caps):
    # Compare against a direct expansion of all eight octants and 81 rows.
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    grid = []
    for y in range(9):
        row = []
        for q in qs:
            a, b, c = lengths(z, q % 4, y, 1, 1, 1, 0, 0)
            b += Q(q == 0, 7)
            forbidden = 2 - z + (q % 4 == 1)
            row.append(entry((a, b, c), caps, z, forbidden))
        grid.extend([row] * 9)
    high, pure = Counter(), Counter()
    for bits in grid[0][0]:
        rows = [sorted((p[bits] for p in row), reverse=True) for row in grid]
        for t in range(1 if bits is None else level, 5):
            width = 2 ** (4 - max(t, level))
            left = 0 if bits is None else width // 2
            values = sorted(mean(row[left:width]) for row in rows)
            if bits is None:
                pure[t, False] = values[-1]
                pure[t, True] = mean(values)
            else:
                high[t, bits, False] = values[-1]
                high[t, bits, True] = mean(values[:54])
    assert core.weights(
        z, level, arm, "1110", caps, 81, keep70=True, boost=True, align112=True
    ) == (high, pure)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    addresses()
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = sorted(here.glob("*.gz"))
    assert [p.stem for p in paths] == ["355T-1110Y-ESL", "355T-1110Y-FSL"]
    tests = special = 0
    base = set()
    aligned = set()
    for path in paths:
        mode = path.stem.split("-")[-1][0]
        cert = json.load(gzip.open(path))
        jobs = {}
        count = 0
        for row, _ in cert:
            if row[0] != "p":
                continue
            req, flag = core.request("355T", row, "1110Y")
            if (req, flag) not in jobs:
                jobs[req, flag] = core.compute_price((req, flag))
            count += 1
            special += flag
            z, level, arm = row[1:4]
            if z < 2:
                assert len(req[0][0]) == 81
                job = (z, level, arm, req[1])
                base.add(job)
                if mode == "E":
                    aligned.add(job)
        margin = core.check(
            "355T",
            "1110Y",
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112=mode,
            parity352="S",
            parity448="L",
        )
        assert margin > 0
        print(path.stem, count, margin, flush=True)
        tests += count
    for z, level, arm, caps in sorted(base):
        audit(z, level, arm, "1110", caps, 81)
    for job in sorted(aligned):
        expanded(*job)
    print("tests", tests, "special", special)
    print("base widths", len(base), "aligned widths", len(aligned))
    print("PASS")


if __name__ == "__main__":
    run()
