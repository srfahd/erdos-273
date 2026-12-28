"""Restore 40 on one octant, checking rank counts against each full test."""

import gzip
import json
from functools import cache
from check import files, here, grid, request, compute_price
from join210.check import S, inside, positions
from row270.sieve import histogram, A, J


@cache
def price(req):
    (shape, caps, order, bands), flag = req
    widths, j = shape
    assert j == 5 and widths == (widths[0],) * 81 and widths[0] >= 32
    part = ((16,) * 81, j)
    assert histogram(part, A, J) == {
        k: v for k, v in histogram(shape, A, J).items() if k[0] >= 4
    }
    return compute_price(((part, caps, order, bands), flag))[40]


if __name__ == "__main__":
    src = here / grid
    replay = (src / "replay.txt").read_text().splitlines()
    assert replay[-1] == "PASS"
    margins = {
        (key, kind): int(value) for key, kind, value in map(str.split, replay[1:-2])
    }
    assert len(margins) == 42
    bounds = []
    for omit in (0, 1):
        for path in files(src / ("without" + str(omit))):
            cut, key = path.stem.split("-")
            total = weight = 0
            quarter = int(key[0])
            for k, v in json.load(gzip.open(path)):
                if k[0] == "p":
                    weight += v
                    if k[1] == omit:
                        meets = inside(quarter, k[2], k[3])
                        assert meets == (tuple(k[1:4]) in positions(8, 2 * quarter))
                        if meets:
                            total += v * price(request(cut, k, key, omit, False))
            gap = margins[path.stem, "without" + str(omit)]
            lower = gap - ((total * 10**15 + weight * S - 1) // (weight * S))
            print(path.stem, omit, gap, lower, flush=True)
            bounds.append(lower)
    assert min(bounds) > 0
    print("minimum", min(bounds))
    print("PASS")
