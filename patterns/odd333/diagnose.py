"""Test transfers of the 333D-1111-ESL comparison, assuming G at 60."""

import gzip, json, sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd333.confirm import core, verifier, finish, leaves, shapes

if not __debug__:
    raise RuntimeError("Enable assertions")


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    verifier.start(*map(Path, sys.argv[1:3]))
    for grid in ('555D', '333T', '555T'):
        shapes(grid)
        for name, branch in leaves():
            key = "1111N" if name == "N" else "1111Y"
            path = here / (name + ".gz")
            cert = json.load(gzip.open(path))
            jobs = {}
            total = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                req, flag = job = core.request(grid, row, key, physical=branch)
                costs = finish.price(req, flag, row[1:4], "G")
                if job in jobs:
                    assert jobs[job] == costs
                jobs[job] = costs
                total += v
            try:
                margin = core.check(
                    grid,
                    key,
                    cert,
                    jobs,
                    verifier.B,
                    keep70=True,
                    boost=True,
                    parity112="E",
                    parity352="S",
                    parity448="L",
                    physical=branch,
                    tail_grid=True,
                    inside330=name in ("outside", "even"),
                    outside330=name == "YN",
                )
            except AssertionError as error:
                ((failed, gap),) = error.args
                assert failed == key and gap < 0
                margin = gap * 10**15 // total
            expected = grid == "333T" and name in ("N", "YN")
            assert (margin > 0) == expected
            print(grid, "11" + str(branch.third), name, branch.q336, margin, flush=True)
    print("PASS")


if __name__ == "__main__":
    run()
