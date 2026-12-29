"""Keep the three pure charges together on one profile of 333D-1010Y."""

from collections import Counter
from itertools import product
from pathlib import Path
import gzip
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.transfer import (
    adjusted,
    frames,
    combined,
    core,
    here,
    verifier,
    compare,
    shapes,
    audit,
    Q,
)

labels = (768, 1152, 1296)
regions = (0, 1, 3, 5)
grid = "333D"
key = "1010Y"
scale = 10**15


def prices(cert):
    L = Counter()
    weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        pos = z, l, u = tuple(row[1:4])
        weight += v
        req, flag = core.request(grid, row, key)
        shape, fees = core.geometry(grid, z, l, u)
        if z < 2:
            _, pure = core.weights(
                z,
                l,
                u,
                key[:4],
                req[1],
                len(shape[0]),
                keep70=True,
                boost=True,
                align112=True,
            )
        for m in labels:
            assert m % 24 == 0 and m % 16 == 0
            factor = pure[4, m % 9 != 0] if z < 2 else Q(1)
            L[m, pos] += v * fees[m] * factor / core.S
    assert weight > 0
    result = {}
    for m in labels:
        by_address = {r: sum(L[m, p] for p in core.positions(24, r)) for r in range(24)}
        full = max(by_address.values())
        result[m, None] = full * scale / weight
        for z in regions:
            restricted = max(
                q for r, q in by_address.items() if 3 * (r % 2) + r % 3 == z
            )
            result[m, z] = (full - restricted) * scale / weight
    return result


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    frames()
    original = core.geometry
    shapes(grid)
    widths = set()
    failures = []
    tests = special = 0
    union = set()
    try:
        core.geometry = adjusted(grid, combined(3)["3n", "5", 0])
        for branch in ("H1", "G270"):
            for b, c in product("LS", repeat=2):
                suffix = "E" + b + c
                path = here / branch / f"{grid}-{key}-{suffix}.gz"
                n, d, gap, base, _, check, _ = compare(grid, path, widths, branch)
                assert base == check < 0
                tests += n
                special += d
                delta = prices(json.load(gzip.open(path)))
                print(branch, suffix, base)
                for m in labels:
                    assert base + delta[m, None] // 1 > 0
                    print(m, *(int(base + delta[m, z] // 1) for z in (*regions, None)))
                left = []
                for xyz in product(regions, repeat=3):
                    lower = base + sum(delta[m, z] for m, z in zip(labels, xyz)) // 1
                    if lower <= 0:
                        assert xyz[1] != 0 and xyz[2] != 0
                        if suffix == "ELS":
                            assert xyz[1] == 5
                        left.append("".join(map(str, xyz)))
                    else:
                        failures.append(lower)
                union.update(left)
                print("remaining", len(left), *left, flush=True)
    finally:
        core.geometry = original
    for job in sorted(widths):
        audit(*job)
    assert len(union) == 13 and len(failures) == 461
    print("tests", tests, "double events", special, "widths", len(widths))
    print("positive", len(failures), "minimum", min(failures))
    print("union", len(union), *sorted(union))
    print("PASS")


if __name__ == "__main__":
    run()
