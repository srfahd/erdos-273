"""Position of 180 on the first physical profile of 333D-1010Y."""

from dataclasses import dataclass
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.companions import (
    Q,
    core,
    verifier,
    here,
    grid,
    key,
    adjusted,
    combined,
    unrestricted,
    new_widths,
    ordinary,
    shapes,
)
from third180.verify import Position
from oct240.confirm import audit
from fine70.replay import corrected, virtual

original_low = core.low


@dataclass(frozen=True)
class Case(Position):
    method: str = ""
    marked: int | None = None

    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        if z == 0 and self.method in ("T", "Y"):
            assert n == 81 and self.third == 1 and excess == 0
            qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
            if self.method == "T":
                # In the third of 180 use the even half or quarter 1.
                count = 3 * sum((q % 4 == 1 if self.half else q % 2 == 0) for q in qs)
            else:
                # The two binary sets on the ninth of 270 are disjoint.
                assert self.half == 1
                count = sum(q % 4 != 3 for q in qs)
            excess = Q(40 * count, len(qs) * 9 * (1000 - cap))
        return bands, excess


def plan():
    for half in (0, 1):
        yield Case(-1, 0, half, 0), f"0{half}0"
        for method in ("TFA" if half == 0 else "TY"):
            yield Case(-1, 0, half, 1, method), f"0{half}1-{method}"
    for q in range(0, 8, 2):
        yield Case(-1, 0, 1, 1, "G", q), "011-G" + str(2 if q == 6 else q)


def widths(z, level, arm, orient, caps, n, *args, **kwargs):
    branch = kwargs["physical"]
    assert orient == "1010" and n == 81 and branch.region == 0
    if z == 0:
        return ordinary(z, level, arm, orient, caps, n, *args, **kwargs)
    assert z == 1 and kwargs.get("align112")
    return new_widths(level, arm, caps, branch.marked)


def restrict(cut, k, L, *args, **kwargs):
    assert (cut, k) == (grid, key)
    branch = kwargs.get("physical")
    # core.low receives the physical branch as a positional argument.
    if branch is None:
        (branch,) = (item for item in args if isinstance(item, Case))
    charge = original_low(cut, k, L, *args, **kwargs)
    for m in (330, 336, 378, 396):
        assert m in unrestricted and m % 6 == 0
        t = gcd(24, m)
        fees = [sum(L[pos, m] for pos in core.positions(t, r)) for r in range(t)]
        choices = range(4, t, 6)
        if m == 336:
            choices = [
                r
                for r in choices
                if r % 4 == 0
                and (branch.marked is None or r % 8 == 2 * branch.marked % 8)
            ]
        charge -= Q(max(fees) - max(fees[r] for r in choices), core.S)
    assert charge >= 0
    return charge


@cache
def price(pair, sixths, child):
    req, flag = pair
    if child:
        assert not flag and sixths == 0
        return corrected(req, flag, "G150", (0, 1, 0), vertical=True)
    full = core.compute_price(pair)
    if not sixths:
        return full
    assert not flag and sixths in (1, 3, 4)
    other = virtual(req, "G270")
    assert full.keys() == other.keys()
    return {m: ((6 - sixths) * v + sixths * other[m] + 5) // 6 for m, v in full.items()}


def evaluate(branch, flags, path, checks):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = 0
    for row, _ in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        req, flag = pair = core.request(grid, row, key, physical=branch)
        tests += 1
        special += flag
        sixths = 0
        if z == 0:
            checks.add(
                (Position(-1, 0, branch.half, branch.third), z, l, u, req[1], 81)
            )
            if branch.method in ("A", "G"):
                sixths = int(branch.method == "G") + 3 * int(
                    l >= 2 and u % 2 == branch.half
                )
        cost = price(pair, sixths, z == 0 and branch.method == "F")
        assert jobs.setdefault(pair, cost) == cost
    margin = core.check(
        grid,
        key,
        cert,
        jobs,
        verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        parity352=flags[1],
        parity448=flags[2],
        physical=branch,
        tail_grid=True,
    )
    assert tests and margin > 0
    return tests, special, margin


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes(grid)
    original = core.geometry
    files, checks = set(), set()
    results = []
    try:
        core.geometry = adjusted(grid, combined(3)["3n", "5", 0])
        core.weights = widths
        core.low = restrict
        for branch, name in plan():
            for b, c in product("LS", repeat=2):
                flags = "E" + b + c
                path = here / "first" / (flags + "-" + name + ".gz")
                files.add(path)
                row = evaluate(branch, flags, path, checks)
                results.append(row)
                print(flags, name, branch.marked, *row, flush=True)
    finally:
        core.geometry = original
        core.weights = ordinary
        core.low = original_low
    for check in checks:
        audit(*check)
    assert (
        files == set(here.glob("first/*.gz"))
        and len(files) == 40
        and len(results) == 44
    )
    print(
        "files",
        len(files),
        "comparisons",
        len(results),
        "tests",
        sum(x[0] for x in results),
        "double events",
        sum(x[1] for x in results),
    )
    print("region 0 checks", len(checks), "minimum", min(x[2] for x in results))
    print("PASS")


if __name__ == "__main__":
    run()
