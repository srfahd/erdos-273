"""Measure the transfer of the 331D weights to 333D at orientation 1111."""

import gzip
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "double1111"))
from verify import core, verifier, partition, leaves, audit, Fixed
from extend355.confirm import shapes


def compare(grid, flags, branch, suffix, cert, prices, widths):
    key = "1111" + suffix
    weight = area = count = double = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        req, flag = job = core.request(grid, row, key, physical=branch)
        if job not in prices:
            prices[job] = core.compute_price(job)
        count += 1
        double += flag
        z, l, u = row[1:4]
        w = req[0][0]
        if z < 2:
            n = len(w)
            assert n == 81 - int(z == 1 and grid == "331D")
            shape = branch if z == branch.region else Fixed(-1, 3, 0, 0)
            widths.add((shape, z, l, u, req[1], n))
            if z == 1:
                assert not branch.loss(z, l, u, req[1][0], n)[1]
        weight += v
        area += v * sum(w)
    assert count and weight > 0
    try:
        margin = core.check(
            grid,
            key,
            cert,
            prices,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=flags[1],
            parity448=flags[2],
            physical=branch,
            tail_grid=True,
        )
        assert margin > 0
    except AssertionError as error:
        ((failed, gap),) = error.args
        assert grid == "333D" and failed == key and gap < 0
        margin = gap * 10**15 // weight
    return margin, weight, area, count, double


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    partition()
    verifier.start(*map(Path, sys.argv[1:3]))
    for g in ("331D", "333D"):
        shapes(g)
    prices = {}
    widths = set()
    files = set()
    tests = doubles = 0
    margins = []
    print("parity position gap331 gap333 change_in_demand")
    for flags in ("ELL", "ESL", "ESS"):
        for branch, suffix, code in leaves():
            file = code if suffix else code[:2]
            path = here / f"{flags}-{file}.gz"
            files.add(path)
            cert = json.load(gzip.open(path))
            old, w, area, n, d = compare(
                "331D", flags, branch, suffix, cert, prices, widths
            )
            new, u, changed, count, double = compare(
                "333D", flags, branch, suffix, cert, prices, widths
            )
            assert (w, n, d) == (u, count, double)
            delta = (changed - area) * 10**15 // (256 * 243 * w)
            assert (new < 0) == (code in ("000", "110", "111"))
            print(flags, code, old, new, delta, flush=True)
            margins.append(new)
            tests += count
            doubles += double
    assert len(files) == 18 and files == set(here.glob("*.gz"))
    for job in widths:
        audit(*job)
    print(
        "per grid",
        len(files),
        "files",
        len(margins),
        "comparisons",
        tests,
        "tests",
        doubles,
        "double events",
    )
    print(
        "333D positive",
        sum(m > 0 for m in margins),
        "negative",
        sum(m < 0 for m in margins),
    )
    print("PASS")


if __name__ == "__main__":
    run()
