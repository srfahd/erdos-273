"""Audit the residual placements and every cap at 5. No optimization or compiled code."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from row270.check import regions, saving_on_grid
from loss0100.confirm import key


def audit(row_counts=(80, 81)):
    tests = 0
    for z, d, n, h, a in product((0, 1), range(801), row_counts, (0, 1, 2), (0, 1)):
        bands, pure, excess = saving_on_grid(d, z, h, a, ((128,) * n, 5))
        assert not excess
        lo, hi = bands
        assert all(0 <= v * (1000 - d) <= 800 - d for v in lo + hi)

        def strips(xs):
            assert xs[2] == xs[3]
            return xs[2], xs[1], xs[0], xs[0]

        for half, two in product((0, 1), repeat=2):
            if h != 2 and h != half:
                continue

            def row(raised):
                return sorted(
                    max(
                        0,
                        min(
                            800,
                            208
                            + 240 * (z == 0)
                            + 200 * (x == 0)
                            + 200 * (z == 1 and x % 2 == half)
                            + 40 * (x % 2 == two)
                            + 200 * raised,
                        )
                        - d,
                    )
                    for x in range(4)
                )

            ordinary, extra = row(False), row(True)
            count = (n - 72) if z == a else 0
            for j, width in enumerate((4, 2, 1)):
                base = sum(ordinary[:width])
                total = base * (n - count) + count * sum(extra[:width])
                inner = sum(strips(lo)[:width]) * (1000 - d)
                outer = sum(strips(hi)[:width]) * (1000 - d)
                assert inner <= base and 27 * inner + (n - 27) * outer <= total
                assert width * (1000 - d) * pure[0][j] <= base
                assert n * width * (1000 - d) * pure[1][j] <= total
                tests += 1
    print("prefixes", tests)


def labels(here=here, word="0101000"):
    assert word in ("0101000", "0101103")
    source = "regions1000" if word == "0101000" else "regions1103"
    survivor = (int(word[4]), 0, 0)
    weights = Counter()
    for p in product(regions, regions, regions, regions, regions, (0, 3)):
        cut = key(*p)
        if cut is None:
            cut = str(p[0]) * 3 + ("T" if p[-1] else "D")
        if (here.parent / source / ("Z-" + cut + ".gz")).is_file():
            weights[cut] += 1
    size = (17, 348) if word == "0101000" else (21, 862)
    assert (len(weights), sum(weights.values())) == size
    space = {c: set(product(regions, regions, (0, 1))) for c in weights}
    expected = set()
    for path in sorted(here.glob("*.gz")):
        cut, tag = path.stem.split("-")
        choices = {"0": (0,), "1": (1,), "S": (3, 5), "J": regions, "X": (1, 3, 5)}
        f, k, r = tag
        for p in product(choices[f], choices[k], (0, 1) if r == "J" else choices[r]):
            space[cut].remove(p)
        expected.add(
            (
                cut,
                2 if r == "J" else int(r),
                {"0": 0, "1": 1, "S": 3, "J": 4, "X": 5}[k],
                f,
            )
        )
    assert len(expected) == len(list(here.glob("*.gz")))
    assert all(v in (set(), {survivor}) for v in space.values())

    def replay(name):
        out = {}
        rows = (here / name).read_text().splitlines()
        assert rows[-1] == "PASS"
        for row in rows:
            if row.startswith(word + " "):
                _, c, h, a, f, m = row.split()
                k = (c, int(h), int(a), f)
                assert k not in out and int(m) > 0
                out[k] = int(m)
        assert set(out) == expected
        return out

    a, b = map(replay, ("replay.txt", "confirm.txt"))
    assert all(a[t] <= b[t] for t in expected)
    print(
        "margins",
        min(a.values()),
        min(b.values()),
        "maximum difference",
        max(b[t] - a[t] for t in expected),
    )
    print(
        "physical assignments",
        32 * sum(weights.values()),
        "unresolved",
        sum(weights[c] * len(v) for c, v in space.items()),
    )
    print("closed grids", *sorted(c for c, v in space.items() if not v))
    print("open at", "".join(map(str, survivor)), *sorted(c for c, v in space.items() if v))
    print("PASS")


if __name__ == "__main__":
    audit()
    labels()
