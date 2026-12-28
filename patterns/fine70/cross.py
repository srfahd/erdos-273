"""Signed comparisons after locating 180 and 240 relative to the region of 42."""

from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

from replay import core, verifier, corrected, audit
from short import price

here = Path(__file__).resolve().parent


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = sorted(here.glob("cross/*.gz")) + sorted(
        (here.parent / "trials355").glob("cross/*.gz")
    )
    assert len(paths) == 8 and {p.stem for p in paths} == {
        grid + "-1010Y-ESS-" + a + b
        for grid, a, b in product(("550T", "551D"), "01", "01")
    }
    widths = set()
    for path in paths:
        grid, key, flags, bits = path.stem.split("-")
        cert = json.load(gzip.open(path))
        jobs = {}
        count = weight = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            req, flag = core.request(grid, row, key)
            z, l, u = row[1:4]
            count += 1
            weight += v
            if z < 2:
                n = len(req[0][0])
                assert n == 81 - int(
                    (grid == "550T" and z == 0) or (grid == "551D" and z == 1)
                )
                widths.add((z, l, u, key[:4], req[1], n, True))
            kernel = price if grid == "550T" else corrected
            costs = kernel(req, flag, "G270", (z, l, u))
            if (req, flag) in jobs:
                assert jobs[req, flag] == costs
            jobs[req, flag] = costs
        assert count > 0 and weight > 0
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
                parity448="S",
                in_one=bits,
            )
        except AssertionError as error:
            ((label, gap),) = error.args
            assert label == key and gap < 0
            margin = gap * 10**15 // weight
        good = path.parent.parent == here
        assert good == (bits[0 if grid == "550T" else 1] == "1")
        assert margin != 0 and (margin > 0) == good
        print(path.stem, count, margin, flush=True)
    for job in sorted(widths):
        audit(*job)
    print("widths", len(widths))
    print("PASS")


if __name__ == "__main__":
    run()
