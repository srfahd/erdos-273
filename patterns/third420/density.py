"""Convert the archived margins to lower bounds on the joint projection."""

import gzip
import json
from fractions import Fraction as Q
from itertools import product

from check import files, here

if not __debug__:
    raise RuntimeError("Enable assertions")


def lower(path, floor, z, h):
    # We average over all 2,3,5 positions before conditioning on the
    # support of 420 after dropping the 7-coordinate.
    targets = {h: Q(), h + 2: Q()}
    total = 0
    with gzip.open(path) as f:
        for k, v in json.load(f):
            if k[0] != "p":
                continue
            total += v
            if k[1] != z:
                continue
            _, _, l, u, i, j, _, _ = k
            for q in targets:
                if q % (2 ** (l - 1)) == u:
                    targets[q] += Q(1000000 * v, (1000 - i) * (1000 - j))
    peak = max(targets.values()) / total
    result = Q(420 * floor, 10**15) / peak
    assert 0 < result <= 1
    return result


if __name__ == "__main__":
    report = (here / "replay.txt").read_text().splitlines()
    assert report[-1] == "PASS"
    margins = {s.split()[0]: int(s.split()[1]) for s in report[1:-2]}
    entries = files(here)
    assert set(margins) == {path.stem for path in entries}
    for z, h in product((0, 1), repeat=2):
        bound, case = min(
            (lower(path, margins[path.stem], z, h), path.stem) for path in entries
        )
        print("region", z, "half", h, "lower ppm", int(bound * 10**6), "at", case)
    print("PASS")
