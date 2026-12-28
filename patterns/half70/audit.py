"""Enumerate physical choices and reprice the first region by binary rank."""

import gzip
import json
from collections import Counter
from functools import cache
from itertools import product

from check import files, here, request, compute_price, S, grid
from join210.check import positions
from row270.sieve import histogram, A, J


def partition():
    seen = Counter()
    for b, s, h, p, a, r in product(range(2), range(4), range(2), range(2),
                                    (0, 1, 3, 5), (0, 1, 3, 5)):
        k = f"{s % 2 ^ b}{h ^ b}{p ^ b}"
        if k in ("101", "111"):
            k += str(min(r, 3))
            if r == 0:
                k += "Y" if a == 1 else "N"
        else:
            k += "2"
        seen[f"{grid}-{k}"] += 1
    assert len(seen) == 14 and sum(seen.values()) == 512
    assert set(seen) == {path.stem for path in files(here)}
    # In transformed coordinates x=0 or 2 mod 4 lies on the large parity.
    halves = [{k for k in positions(4, i) if k[0] == 0} for i in (0, 2)]
    assert halves[0] & halves[1] == {(0, 1, 0)}
    assert halves[0] | halves[1] == {k for k in positions(2, 0) if k[0] == 0}
    print("placements", sum(seen.values()), "files", len(seen))
    return halves


@cache
def rate(req):
    return compute_price((req, False))[70]


def audit():
    halves = partition()
    report = (here / "replay.txt").read_text().splitlines()
    assert report[-1] == "PASS"
    margins = {s.split()[0]: list(map(int, s.split()[1:])) for s in report[2:-2]}
    assert len(margins) == len(files(here))
    original = histogram(((128,) * 81, 5), A, J)
    compressed = histogram(((64,) * 81, 5), A, J)
    assert compressed == {k: v for k, v in original.items() if k[0] >= 2}
    counts = Counter()
    full = changed = 0
    by_depth = []
    for path in files(here):
        cut, key = path.stem.split("-")
        omitted, gap, other = margins[path.stem]
        weight = 0
        costs = [0, 0]
        saving = 0
        for k, v in json.load(gzip.open(path)):
            counts[k[0]] += 1
            if k[0] != "p":
                continue
            weight += v
            if k[1] != 0:
                continue
            pos = tuple(k[1:4])
            req, flag = request(cut, k, key)
            assert not flag
            q = rate(req)
            for i, mask in enumerate(halves):
                if pos in mask:
                    costs[i] += v * q
            if pos == (0, 1, 0):
                (widths, j), caps, order, bands = req
                assert widths == (128,) * 81 and j == 5
                d = rate((((64,) * 81, 5), caps, order, bands))
                assert d <= q
                full += 1
                changed += d < q
                saving += v * (q - d)
        den = S * weight
        assert gap == omitted + (-costs[1] * 10**15 // den) and gap > 0
        assert other == omitted + 1 - costs[0] * 10**15 // den
        by_depth.append(omitted + 1 - (costs[0] - saving) * 10**15 // den)
    print("records", sorted(counts.items()))
    print("whole region tests", full, "prices lowered by rank restriction", changed)
    print("other half with rank restriction", len(by_depth),
          "negative upper bounds", sum(t < 0 for t in by_depth), "largest", max(by_depth))
    print("PASS")


if __name__ == "__main__":
    audit()
