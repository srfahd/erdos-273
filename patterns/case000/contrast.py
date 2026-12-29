"""Recheck one 333D-1111-ESL address before and after the count modulo 25."""

import gzip
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from case000.confirm import core, verifier, Mark, finish, shapes


class Old(Mark):
    fractional = False


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    grid, key = "333D", "1111Y"
    shapes(grid)
    cert = json.load(gzip.open(here / "ESL-even.gz"))
    ordinary = Old(-1, 0, 0, 0, 2)
    refined = Mark(-1, 0, 0, 0, 2)
    prices = {}
    weight = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        weight += v
        req, flag = job = core.request(grid, row, key, physical=ordinary)
        assert job == core.request(grid, row, key, physical=refined)
        costs = finish.price(req, flag, row[1:4], "G")
        assert prices.setdefault(job, costs) == costs
    assert weight > 0

    def compare(branch):
        return core.check(
            grid,
            key,
            cert,
            prices,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352="S",
            parity448="L",
            physical=branch,
            tail_grid=True,
            inside330=True,
        )

    try:
        compare(ordinary)
    except AssertionError as error:
        ((failed, gap),) = error.args
        assert failed == key and gap < 0
        print("earlier", gap * 10**15 // weight)
    else:
        raise AssertionError("Expected the earlier margin to be negative")
    margin = compare(refined)
    assert margin > 0
    print("modulo 25", margin)
    print("PASS")


if __name__ == "__main__":
    run()
