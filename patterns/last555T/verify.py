"""Separate 750, 400, 336 and the half of 396 for 555T-1111."""

from dataclasses import dataclass
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from even1111T.extra import (
    Case,
    original,
    ordinary,
    shapes,
    key,
    physical,
    core,
    verifier,
    evaluate,
    low as regional,
)


@dataclass(frozen=True)
class Mark(Case):
    h396: int = -1


def low(g, k, L, *args, **kwargs):
    (b,) = (v for v in args if isinstance(v, Mark))
    v = regional(g, k, L, *args, **kwargs)
    if b.h396 < 0:
        return v
    # The regional price already restricts 396 to r = 4 mod 6.
    fees = [sum(L[pos, 396] for pos in core.positions(12, r)) for r in (4, 10)]
    assert b.h396 in (0, 1)
    return v - core.Q(max(fees) - fees[b.h396], core.S)


def widths(z, l, u, orient, caps, n, *args, **kwargs):
    if not z:
        return ordinary(z, l, u, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1111" and kwargs["align112"] and n == 81
    b = kwargs["physical"]
    return physical(l, u, caps, n, -1, -1, True, b.h396, b.q336, True, b.column)


def plan():
    for flags, c in product(("ELL", "ELS", "ESL", "ESS"), (None, *range(-1, 8))):
        col = (
            "out" if c is None else "small" if c == -1 else str(c if c <= 4 else c - 4)
        )
        if c in (1, 3, 5, 7) and flags.endswith("L"):
            yield flags, c, -2, -1, flags + "-odd-X"
            for q in (0, 2, 4, 6):
                if flags == "ELL":
                    p = 2 if q == 6 or (q == 4 and col == "3") else q
                    yield flags, c, q, -1, f"{flags}-{col}-{p}"
                else:
                    for h in (0, 1):
                        yield flags, c, q, h, f"{flags}-{col}-{q%4}-{h}"
        else:
            yield flags, c, None, -1, f"{flags}-{col}"


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert core.low is original and core.weights is ordinary and key == "1111Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("555T")
    core.low = low
    core.weights = widths
    paths = set()
    results = []
    try:
        for flags, c, q, h, ref in plan():
            b = Mark(-1, 0, 0, 0, q, "F", c, h)
            path = here / (ref + ".gz")
            paths.add(path)
            print("400", c, "396", h, end=" ")
            results.append(evaluate("555T", path, flags, b, None))
    finally:
        core.low = original
        core.weights = ordinary
    assert paths == set(here.glob("*.gz")) and len(results) == 88
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(w[0] for w in results),
        "double events",
        sum(w[1] for w in results),
    )
    print("minimum", min(w[2] for w in results))
    print("PASS")


if __name__ == "__main__":
    run()
