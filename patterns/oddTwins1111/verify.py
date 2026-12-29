"""The two region-1 placements left at 180 in 333T-1111 ESL."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd1111T.verify import (
    Mark,
    core,
    verifier,
    shapes,
    original,
    ordinary,
    restrict,
    key,
    physical,
    entry,
)

sys.path.insert(0, str(here.parent / "pairs550"))
from pairs550.finish import price

price = cache(price)


@dataclass(frozen=True)
class Case(Mark):
    r: int = -2
    s: int = -2
    h: int = -2

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 8 * (z == 0 == self.s) + 40 * (q == self.r)


def low(g, k, L, *args, **kwargs):
    (b,) = (v for v in args if isinstance(v, Case))
    v = restrict(g, k, L, *args, **kwargs, locations={330: "1", 378: "1", 396: "1"})
    for m, t in ((196, 4), (400, 8), (750, 6)):
        assert m in core.mixed
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        if m == 196:
            if b.h == -2:
                continue
            best = max(fees[1::2]) if b.h == -1 else fees[2 * b.h]
        elif m == 750:
            assert b.s in (-1, 0)
            best = max(fees[r] for r in (3, 4, 5)) if b.s == -1 else fees[0]
        elif b.r == -2:
            continue
        else:
            best = max(fees[1::2]) if b.r == -1 else fees[2 * b.r % 8]
        v -= core.Q(max(fees) - best, core.S)
    assert v >= 0
    return v


@cache
def frac(l, u, caps, col, reg, h):
    table = []
    for q in range(8):
        if q % 2 ** (l - 1) != u:
            continue
        a = Q(
            448 + 200 * (q % 4 == 1) + 240 * (q % 2) + 40 * (q == col) + 8 * (reg == 0),
            1000,
        )
        b = Q((q % 2 == 0) + (q == 0), 7) + Q(q % 2 == h, 49)
        k = 2 + (q % 4 == 1) + Q(1 + q % 2, 5)
        table.append(entry((a, b, Q(1, 11)), caps, 0, k))
    high, pure = Counter(), Counter()
    for bits in table[0]:
        row = sorted((c[bits] for c in table), reverse=True)
        for t in range(1 if bits is None else l, 5):
            w = 2 ** (4 - max(t, l))
            count = 0 if bits is None else w // 2
            val = sum(row[count:w]) / (w - count)
            if bits is None:
                pure[t, True] = pure[t, False] = val
            else:
                high[t, bits, True] = high[t, bits, False] = val
    return high, pure


def widths(z, l, u, k, caps, n, *args, **kwargs):
    assert k == "1111" and n == 81 and z in (0, 1) and kwargs["align112"]
    b = kwargs["physical"]
    if not z:
        return frac(l, u, caps, b.r, b.s, b.h)
    return physical(l, u, caps, n, 1, b.third, True, -1, b.q336, True, b.r, b.h)


def plan():
    for t, q in product((0, 1), (-2, 0, 2, 4, 6)):
        # q indexes 336. The extra octant field in Case is for 240 and stays free.
        ref = "out" if q == -2 else str(q if q < 6 else 2)
        yield Case(-1, 1, 1, t, q, -2, -1, -2), ref + "-away"
        if q == -2:
            yield Case(-1, 1, 1, t, q, -2, 0, -2), ref + "-all"
            continue
        for r in range(-1, 8):
            code = "small" if r == -1 else str(r if r <= 4 else r - 4)
            if r > 0 and r % 2:
                yield Case(-1, 1, 1, t, q, r, 0, -1), "196-small"
                yield Case(-1, 1, 1, t, q, r, 0, 1), "196-odd"
                yield Case(-1, 1, 1, t, q, r, 0, 0), ref + "-" + code
            else:
                yield Case(-1, 1, 1, t, q, r, 0, -2), ref + "-" + code


def evaluate(b, p):
    cert = json.load(gzip.open(p))
    jobs = {}
    tests = double = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        pair = core.request("333T", row, key, physical=b)
        fees = price(*pair, tuple(row[1:4]), "G")
        assert jobs.setdefault(pair, fees) == fees
        tests += 1
        double += pair[1]
    m = core.check(
        "333T",
        key,
        cert,
        jobs,
        verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        physical=b,
        tail_grid=True,
        parity352="S",
        parity448="L",
    )
    assert m > 0 and tests > 0
    return tests, double, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert key == "1111Y" and core.low is original and core.weights is ordinary
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    core.low = low
    core.weights = widths
    rows = []
    seen = set()
    files = set()
    try:
        for b, name in plan():
            assert b not in seen and b.octant == -1 and b.half60 == 1
            seen.add(b)
            p = here / "w" / (name + ".gz")
            files.add(p)
            a = evaluate(b, p)
            rows.append(a)
            print("11" + str(b.third), b.q336, b.s, b.r, b.h, *a, flush=True)
    finally:
        core.low = original
        core.weights = ordinary
    assert files == set((here / "w").glob("*.gz")) and len(files) == 25
    assert len(rows) == 148
    print(
        "files",
        len(files),
        "comparisons",
        len(rows),
        "tests",
        sum(x[0] for x in rows),
        "double events",
        sum(x[1] for x in rows),
        "minimum",
        min(x[2] for x in rows),
    )
    print("PASS")


if __name__ == "__main__":
    run()
