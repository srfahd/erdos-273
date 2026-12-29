"""The octant of 336 in one comparison for 335D-1010Y-ESS."""

from collections import Counter
from dataclasses import dataclass
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from third180.verify import (
    Position,
    Collision,
    address,
    core,
    verifier,
    corrected,
    audit,
)
from fine70.replay import virtual, audit as basic_audit
from extend355.confirm import shapes

grid, key = "335D", "1010Y"


@dataclass(frozen=True)
class Mark(Position):
    q336: int = -2

    def admitted(self, m, r, z):
        if m != 336:
            return super().admitted(m, r, z)
        if self.q336 == -2:
            return z != 1 or r % 4 != 0
        assert self.q336 in (0, 2, 4)
        return z == 1 and r % 8 == 2 * (self.q336 % 4)


def leaves():
    for code in ("000", "010", "100", "101", "300"):
        weight = "X" if code == "300" else code[:2]
        yield code, "base", address(code), "base" + weight
    yield "any", "G150", None, "G150"
    for code in ("001", "011", "110", "111"):
        weight = "110" if code == "111" else code
        yield code, "H0", address(code, Collision), "H0-" + weight
        if code == "001":
            yield code, "D", address(code, Collision), "G270-001"
            yield code, "G", address(code), "G270-001"
        elif code == "011":
            for q in (-2, 0, 2, 4):
                yield code, "outside" if q == -2 else "q" + str(q), Mark(
                    -1, 0, 1, 1, q
                ), "G270-011" + ("-outside" if q == -2 else "")
        else:
            yield code, "G270", address(code), "G270-" + weight


def partition():
    assert all(m in core.mixed for m in (180, 240, 270, 336))
    entries = list(leaves())
    assert {here / (name + ".gz") for _, _, _, name in entries} == set(
        here.glob("*.gz")
    )
    for r, t in product(range(12), range(3)):
        z = 3 * (r % 2) + r % 3
        if z not in (0, 1, 3, 5):
            continue
        choices = []
        for code, method, b, _ in entries:
            if b is None:
                assert method == "G150"
                continue
            assert b.octant == -1 and all(
                b.admitted(240, s, 3 * (s % 2) + s % 3) for s in range(24)
            )
            if b.admitted(180, r, z) and (z >= 3 or b.third == min(t, 1)):
                choices.append((code, method))
        assert len({c for c, _ in choices}) == 1
        code = choices[0][0]
        expected = {
            "001": ["H0", "D", "G"],
            "011": ["H0", "outside", "q0", "q2", "q4"],
            "110": ["H0", "G270"],
            "111": ["H0", "G270"],
        }
        assert [m for _, m in choices] == expected.get(code, ["base"])
    # All binary addresses of 336 and all ternary regions, before the octant swap.
    counts = Counter()
    for x in range(48):
        z = 3 * (x % 2) + x % 3
        q = x // 2 % 8
        target = 2 if q == 6 else q
        if z != 1 or x % 4:
            target = -2
        allowed = [
            b.q336
            for _, _, b, _ in entries
            if isinstance(b, Mark)
            and b.admitted(336, x % 24, z)
            and (b.q336 < 0 or b.q336 == target)
        ]
        assert allowed == [target]
        counts[target] += 1
    assert counts == {-2: 44, 0: 1, 2: 2, 4: 1}

    def swap(x):
        return x ^ 8 if x % 8 == 4 else x

    for x, y in product(range(16), repeat=2):
        assert swap(swap(x)) == x and swap(x) % 8 == x % 8
        for height in range(1, 5):
            assert ((x - y) % 2**height == 0) == ((swap(x) - swap(y)) % 2**height == 0)


def costs(req, flag, method, pos):
    z, l, u = pos
    if method == "base" or method == "H0":
        return core.compute_price((req, flag))
    if method == "G" and z == 0 and l > 1 and u % 2 == 0:
        assert not flag and len(req[0][0]) == 81
        full = core.compute_price((req, flag))
        other = virtual(req, "G270")
        assert full.keys() == other.keys()
        return {m: (v + 2 * other[m] + 2) // 3 for m, v in full.items()}
    return corrected(
        req, flag, "G150" if method == "G150" else "G270", pos, vertical=True
    )


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    partition()
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes(grid)
    widths = set()
    basic = set()
    jobs = {}
    total = special = 0
    margins = []
    for code, method, branch, weight in leaves():
        cert = json.load(gzip.open(here / (weight + ".gz")))
        prices = {}
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            z, l, u = pos = tuple(row[1:4])
            req, flag = core.request(grid, row, key, physical=branch)
            if z < 2:
                n = len(req[0][0])
                assert n == 81
                if branch is None:
                    basic.add((z, l, u, key[:4], req[1], n, True))
                else:
                    plain = branch if isinstance(branch, Mark) else address(code)
                    widths.add((plain, z, l, u, req[1], n))
            job = req, flag, method, pos
            if job not in jobs:
                jobs[job] = costs(*job)
            if (req, flag) in prices:
                assert prices[req, flag] == jobs[job]
            prices[req, flag] = jobs[job]
            count += 1
            special += flag
        margin = core.check(
            grid,
            key,
            cert,
            prices,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352="S",
            parity448="S",
            physical=branch,
            tail_grid=True,
        )
        assert count > 0 and margin > 0
        print(code, method, weight, count, margin, flush=True)
        total += count
        margins.append(margin)
    for job in basic:
        basic_audit(*job)
    for job in widths:
        audit(*job)
    print("comparisons", len(margins), "tests", total, "double events", special)
    print("widths", len(widths) + len(basic), "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
