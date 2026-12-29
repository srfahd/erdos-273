"""Signed comparison with physical depths in the tail. No weight search."""

from itertools import product
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "fine70"))
from replay import core, verifier, corrected
from short import price
from tail355.prices import groups


def margin(grid, key, cert, jobs, bits, improved):
    try:
        return core.check(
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
            tail_grid=improved,
        )
    except AssertionError as error:
        ((label, gap),) = error.args
        assert label == key and gap < 0
        weight = sum(v for row, v in cert if row[0] == "p")
        return gap * 10**15 // weight


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    charges, rest = groups()
    print("depth groups", len(charges))
    print("retained part scaled down", sum(charges.values()) * 10**15 // 1)
    print("remaining part scaled down", sum(rest.values()) * 10**15 // 1)
    data = here.parent / "trials355"
    paths = sorted(data.glob("G270/*.gz"))
    assert {p.stem for p in paths} == {
        f"{x}{x}{z}{t}-1010Y-ESS"
        for x, z, t in product((3, 5), (0, 1, 3, 5), "DT")
        if z != 0 or t == "T"
    }
    cross = sorted(data.glob("cross/*.gz"))
    assert {p.stem for p in cross} == {
        "551D-1010Y-ESS-00",
        "551D-1010Y-ESS-10",
        "550T-1010Y-ESS-00",
        "550T-1010Y-ESS-01",
    }
    positive = []
    for path in paths + cross:
        grid, key, suffix, *extra = path.stem.split("-")
        bits = extra[0] if extra else None
        cert = json.load(gzip.open(path))
        jobs = {}
        for row, v in cert:
            if row[0] != "p":
                continue
            req, flag = core.request(grid, row, key)
            kernel = price if grid[2] == "0" else corrected
            costs = kernel(req, flag, "G270", row[1:4])
            if (req, flag) in jobs:
                assert jobs[req, flag] == costs
            jobs[req, flag] = costs
        args = grid, key, cert, jobs, bits
        old = margin(*args, False)
        new = margin(*args, True)
        assert old < 0 and new > old
        print(path.stem, old, new, flush=True)
        if new > 0:
            positive.append(path.stem)
    print("positive", *positive)
    assert positive == ["551D-1010Y-ESS-00", "551D-1010Y-ESS-10"]
    print("PASS")


if __name__ == "__main__":
    run()
