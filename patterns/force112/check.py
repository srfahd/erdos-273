"""Exclude 112 on the small parity and on the large half opposite 28."""

from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent), str(here.parent / "join210")]
from join210 import check as core


def addresses(r):
    # All lifts modulo lcm(112,24).
    locations = {
        (3 * (x % 2) + x % 3, l, (x // 2) % (2 ** (l - 1)))
        for x in range(r, 336, 112)
        for l in (1, 2, 3)
    }
    assert locations == core.positions(8, r % 8)
    return locations


@cache
def price(req):
    return core.compute_price(req)


def verify(path, B):
    cut, code, key = path.stem.split("-")
    cert = json.load(gzip.open(path))
    jobs = {}
    total = tests = 0
    costs = Counter()
    for k, v in cert:
        if k[0] != "p":
            continue
        pos = tuple(k[1:4])
        req = core.request(cut, k, key)
        fees = price(req)
        jobs[req] = {**fees, 112: 0}
        tests += 1
        total += v
        costs[pos] += v * fees[112]
    floor = core.check(cut, key, cert, jobs, B, keep70=True, boost=True)
    branches = {
        "S": [r for r in range(112) if r % 2],
        "H1": [r for r in range(112) if r % 4 == 2],
        "H0": [r for r in range(112) if r % 4 == 0],
    }
    assert sorted(sum(branches.values(), [])) == list(range(112))

    def margin(name):
        cost = max(sum(costs[pos] for pos in addresses(r)) for r in branches[name])
        return floor + (-cost * 10**15 // (total * core.S))

    result = margin(code)
    assert result > 0, (path.stem, result)
    return tests, floor, result


def run():
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    paths = sorted(here.glob("*.gz"))
    assert {p.stem for p in paths} == {
        "-".join(k) for k in product(("333T", "555T"), ("H1", "S"), ("1010Y", "1110Y"))
    }
    totals = []
    print("case tests provisional restored")
    for path in paths:
        result = verify(path, B)
        print(path.stem, *result, flush=True)
        totals.append(result)
    print(
        "tests", sum(t for t, a, b in totals), "minimum", min(b for t, a, b in totals)
    )
    print("PASS")


if __name__ == "__main__":
    run()
