"""The common-digit branch of 011 on the original 555D profile."""

from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.inside180 import (
    core,
    verifier,
    here,
    key,
    shapes,
    original_low,
    ordinary,
    Mark,
    modified,
    restricted,
)
from pure576.first import price

grid = "555D"


def cases():
    for b, c, q in product("LS", "LS", (0, 2, 4, 6)):
        suffix = "E" + b + c
        for zone in (("0", "135") if suffix == "ESS" else ("X",)):
            branch = Mark(-1, 0, 1, 1, q, zone)
            name = f"{grid}-{suffix}{q%4}" + ("-out" if zone == "135" else "")
            yield suffix, branch, name


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes(grid)
    folder = here / "G180"
    assert {p.stem for p in folder.glob("*.gz")} == {x[-1] for x in cases()}
    counts = []
    try:
        core.weights = modified
        core.low = restricted
        for suffix, branch, name in cases():
            cert = json.load(gzip.open(folder / (name + ".gz")))
            prices = {}
            tests = special = 0
            for row, _ in cert:
                if row[0] != "p":
                    continue
                tests += 1
                pair = core.request(grid, row, key, physical=branch)
                special += pair[1]
                _, z, l, u, cap, *rest = row
                sixths = 0
                if z == 0:
                    assert branch.loss(z, l, u, cap, 81)[1] == 0
                    sixths = 1 + 3 * (l >= 2 and u % 2 == 1)
                result = price(pair, sixths, False)
                assert prices.setdefault(pair, result) == result
            margin = core.check(
                grid,
                key,
                cert,
                prices,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352=suffix[1],
                parity448=suffix[2],
                physical=branch,
                tail_grid=True,
            )
            assert margin > 0
            print(
                name, branch.oct336, branch.zone750, tests, special, margin, flush=True
            )
            counts.append((tests, special, margin))
    finally:
        core.low = original_low
        core.weights = ordinary
    assert len(counts) == 20
    print(
        "comparisons",
        len(counts),
        "tests",
        sum(x[0] for x in counts),
        "double events",
        sum(x[1] for x in counts),
        "minimum",
        min(x[2] for x in counts),
    )
    print("PASS")


if __name__ == "__main__":
    run()
