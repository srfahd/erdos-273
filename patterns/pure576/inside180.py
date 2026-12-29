"""The third of 180 cannot contain the ninth of 270 in the two D tuples."""

from dataclasses import dataclass
from itertools import product
from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.whole180 import (
    Q,
    core,
    verifier,
    here,
    key,
    unrestricted,
    ordinary,
    shapes,
    widths,
    original_low,
    Position,
)


@dataclass(frozen=True)
class Mark(Position):
    oct336: int = -1
    zone750: str = "X"

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 8 * (self.zone750 == str(z))


def modified(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert orient == "1010" and n == 81 and branch.region == 0
    if not z:
        return ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1 and kwargs.get("align112") and branch.zone750 in ("X", "0", "135")
    return widths(level, arm, caps, 0, -1, branch.oct336)


def restricted(grid, k, L, *args, **kwargs):
    assert grid in ("333D", "555D") and k == key
    (branch,) = (item for item in args if isinstance(item, Mark))
    charge = original_low(grid, k, L, *args, **kwargs)
    for m in (330, 336, 378, 396, 750):
        if m == 750 and branch.zone750 == "X":
            continue
        assert m in unrestricted and m % 6 == 0
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        valid = [r for r in range(t) if r % 6 == 4]
        if m == 336:
            assert branch.oct336 in (0, 2, 4, 6)
            valid = [r for r in valid if r % 8 == 2 * branch.oct336 % 8]
        elif m == 750:
            valid = [r for r in range(t) if str(3 * (r % 2) + r % 3) in branch.zone750]
        charge -= Q(max(fees) - max(fees[r] for r in valid), core.S)
    assert charge >= 0
    return charge


def cases():
    for grid, half, b, c, q in product(
        ("333D", "555D"), (0, 1), "LS", "LS", (0, 2, 4, 6)
    ):
        code = f"0{half}0"
        suffix = "E" + b + c
        split = grid == "333D" and half == 1 and suffix == "ESS"
        for zone in (("0", "135") if split else ("X",)):
            branch = Mark(-1, 0, half, 0, q, zone)
            name = f"{grid}-{code}-{suffix}{q%4}" + ("-out" if zone == "135" else "")
            yield grid, code, suffix, branch, name


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    for grid in ("333D", "555D"):
        shapes(grid)
    folder = here / "inside180"
    assert {p.stem for p in folder.glob("*.gz")} == {x[-1] for x in cases()}
    jobs = {}
    counts = []
    try:
        core.weights = modified
        core.low = restricted
        for grid, code, suffix, branch, name in cases():
            cert = json.load(gzip.open(folder / (name + ".gz")))
            prices = {}
            tests = special = 0
            for row, _ in cert:
                if row[0] != "p":
                    continue
                tests += 1
                pair = core.request(grid, row, key, physical=branch)
                special += pair[1]
                if pair not in jobs:
                    jobs[pair] = core.compute_price(pair)
                prices[pair] = jobs[pair]
                if row[1] == 0:
                    _, z, l, u, cap, *rest = row
                    qs = [q for q in range(8) if q % (2 ** (l - 1)) == u]
                    overlap = (48 if not branch.half else 88) + 8 * (
                        branch.zone750 == "0"
                    )
                    relevant = sum(
                        (q % 4 == 1 if branch.half else q % 2 == 0) for q in qs
                    )
                    assert branch.loss(z, l, u, cap, 81)[1] == Q(
                        overlap * relevant, 9 * len(qs) * (1000 - cap)
                    )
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
    assert len(counts) == 68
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
    print(
        "price requests",
        len(jobs),
        "sets of refined widths",
        widths.cache_info().misses,
    )
    print("PASS")


if __name__ == "__main__":
    run()
