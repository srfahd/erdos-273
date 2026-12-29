"""The even half of region 0 for 180 in 333D-1111 with 112 aligned."""

from dataclasses import dataclass
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "double1111"))
from verify import core, verifier, partition, audit, Fixed
from extend355.confirm import shapes

sys.path.insert(0, str(here.parent / "pairs550"))
import finish


@dataclass(frozen=True)
class Mark(Fixed):
    q336: int | None = None
    fractional = True

    def admitted(self, m, r, z):
        if m != 336:
            return super().admitted(m, r, z)
        if self.q336 == -2:
            return z != 1 or r % 4 != 0
        assert self.q336 in (0, 2, 4, 6)
        return z == 1 and r % 8 == 2 * (self.q336 % 4)


def leaves(last):
    for a, b in product("LS", last):
        for name, q in (
            ("N", None),
            ("YN", None),
            ("outside", -2),
            *(("even", r) for r in range(0, 8, 2)),
        ):
            yield "E" + a + b, name, Mark(-1, 0, 0, 0, q)


def addresses(directory, last):
    partition()
    assert all(m in core.mixed for m in (180, 198, 240, 270, 330, 336))
    entries = list(leaves(last))
    assert len(entries) == 14 * len(last)
    assert {
        directory / (flags + "-" + name + ".gz") for flags, name, _ in entries
    } == set(directory.glob("*.gz"))
    for _, _, b in entries:
        for x in range(12):
            z = 3 * (x % 2) + x % 3
            assert b.admitted(180, x, z) == (z == 0 and x % 4 == 0)
        assert all(b.admitted(240, r, 3 * (r % 2) + r % 3) for r in range(24))

    count = 0
    for a, b0, i, j, x in product("LS", last, range(2), range(2), range(48)):
        z = 3 * (x % 2) + (x % 3)
        hits = 0
        for flags, name, b in entries:
            if flags != "E" + a + b0 or (name == "N") == bool(i):
                continue
            if i and (name == "YN") == bool(j):
                continue
            if b.q336 is not None:
                if not b.admitted(336, x % 24, z):
                    continue
                if b.q336 >= 0 and b.q336 != (x // 2) % 8:
                    continue
            hits += 1
        assert hits == 1
        count += 1
    print("addresses", count)


def count_children():
    # Normalize 10,30,40,G to 0,1,2,3. Lifts of 100 and 150 use digit 4.
    def full(d):
        return set(range(d, 25, 5))

    cases = 0
    for z, q, third, r, s, d in product(
        range(2), range(4), range(2), full(4), full(4), (2, 4)
    ):
        if r == s:
            continue
        blocked = full(0)
        if z == 0:
            blocked |= full(1) | {s}
        if q % 2:
            blocked |= {r}
        if q == 1:
            blocked |= full(2)
        if z == 0 and q % 2 == 0 and third:
            blocked |= full(d)
        children = 5 * (2 - z + (q == 1)) + (q % 2) + (z == 0)
        if z == 0 and q % 2 == 0 and third:
            children = 15
        assert blocked.isdisjoint(full(3)) and len(blocked) >= children
        cases += 1
    print("digit assignments", cases)


def run(grid="333D", directory=here):
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    assert core is finish.core
    assert grid in ("333D", "555D")
    last = "LS" if grid == "333D" else "L"
    addresses(directory, last)
    count_children()
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes(grid)
    gaps = []
    widths = set()
    jobs = {}
    tests = special = 0
    for flags, name, branch in leaves(last):
        key = "1111N" if name == "N" else "1111Y"
        path = directory / (flags + "-" + name + ".gz")
        cert = json.load(gzip.open(path))
        count = double = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            count += 1
            req, flag = job = core.request(grid, row, key, physical=branch)
            double += flag
            z, l, u = pos = tuple(row[1:4])
            if z < 2:
                n = len(req[0][0])
                assert n == 81
                widths.add((branch, z, l, u, req[1], n))
            costs = finish.price(req, flag, pos, "G")
            if job in jobs:
                assert jobs[job] == costs
            jobs[job] = costs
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
            inside330=name in ("outside", "even"),
            outside330=name == "YN",
        )
        assert margin > 0 and count
        gaps.append(margin)
        tests += count
        special += double
        print(flags, name, branch.q336, count, double, margin, flush=True)
    for job in widths:
        audit(*job)
    print("comparisons", len(gaps), "tests", tests, "double events", special)
    print("widths", len(widths), "requests", len(jobs), "minimum", min(gaps))
    print("PASS")


if __name__ == "__main__":
    run()
