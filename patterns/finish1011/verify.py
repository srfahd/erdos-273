"""Two children outside the common digit and a third at 198."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from third1011.verify import Mark, core, verifier, shapes, price, key
from full331.audit import entry
from join210.audit import lengths, mean

branch = Mark(-1, 0, 1, 0)
ordinary = core.weights


@cache
def matrices(z, level, arm):
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]

    @cache
    def cell(q, y, X, t):
        a, b, c = lengths(z, q % 4, y, 1, 0, 1, 1, X)
        a += Q(z == 0 and q % 2 == 1 and y % 3 == 0, 5)
        b += Q(q == 0, 7)
        c += Q(z == 1 and y % 3 == t, 11)
        # Forbidden first digits outside G and extra children on odd q.
        excluded = (
            2 - z + (q % 4 == 1) + (z == 0 and q % 2 == 0) + Q((2 - z) * (q % 2), 5)
        )
        return a, b, c, excluded

    return {
        tuple(sorted(tuple(cell(q, y, X, t) for q in qs) for y in range(9)))
        for X, t in product(range(9 if z else 1), range(3 if z else 1))
    }


@cache
def bands(z, level, arm, caps):
    high, pure = Counter(), Counter()
    for matrix in matrices(z, level, arm):
        table = [
            [entry((a, b, c), caps, z, k) for a, b, c, k in line] for line in matrix
        ]
        for bits in table[0][0]:
            rows = [sorted((e[bits] for e in row), reverse=True) for row in table]
            for rank in range(1 if bits is None else level, 5):
                w = 2 ** (4 - max(rank, level))
                lo = 0 if bits is None else w // 2
                values = sorted(mean(row[lo:w]) for row in rows)
                if bits is None:
                    pure[rank, False] = max(pure[rank, False], values[-1])
                    pure[rank, True] = max(pure[rank, True], mean(values))
                else:
                    high[rank, bits, False] = max(high[rank, bits, False], values[-1])
                    high[rank, bits, True] = max(
                        high[rank, bits, True], mean(values[:6])
                    )
    return high, pure


def modified(z, level, arm, orient, caps, n, *args, **kwargs):
    assert orient == "1011" and z in (0, 1) and n == 81
    assert kwargs["physical"] == branch and kwargs["align112"]
    return bands(z, level, arm, caps)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    assert key == "1011Y" and branch.half60 == 0
    files = set()
    results = []
    core.weights = modified
    try:
        for grid, b, c in product(("555T", "333T"), "LS", "LS"):
            shapes(grid)
            flags = "E" + b + c
            path = here / grid / (flags + ".gz")
            files.add(path)
            cert = json.load(gzip.open(path))
            jobs = {}
            cnt = d = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                cnt += 1
                z, l, u = row[1:4]
                pair = core.request(grid, row, key, physical=branch)
                d += pair[1]
                sixths = 3 if not z and l >= 2 and u % 2 else 0
                fees = price(pair, sixths, False)
                assert jobs.setdefault(pair, fees) == fees
            margin = core.check(
                grid,
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352=b,
                parity448=c,
                physical=branch,
                inside330=True,
                tail_grid=True,
            )
            assert cnt > 0 and margin > 0
            results.append((cnt, d, margin))
            print(grid, flags, cnt, d, margin, flush=True)
    finally:
        core.weights = ordinary
    assert len(files) == len(results) == 8 and files == set(here.glob("*/*.gz"))
    print(
        "files",
        len(files),
        "comparisons",
        len(results),
        "tests",
        sum(r[0] for r in results),
        "double events",
        sum(r[1] for r in results),
    )
    print("widths", bands.cache_info().misses, "minimum", min(r[-1] for r in results))
    print("PASS")


if __name__ == "__main__":
    run()
