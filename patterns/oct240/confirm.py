"""Physical lengths from the octant of 240 and the half and third of 180."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import cache
import gzip, json, sys
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "by112"))
import check as verifier
from full331.audit import entry, avg
from join210.audit import lengths, mean

core = verifier.core


@dataclass(frozen=True)
class Physical:
    octant: int
    region: int = -1
    half: int = -1
    third: int = -1
    region240 = 0

    def admitted(self, m, r, z):
        if m == 240:
            if self.octant == -1:
                return z != 0
            return z == self.region240 and (r // 2) % 4 == self.octant % 4
        assert m == 180
        if self.region == -1:
            return True
        if self.region == 3:
            return z in (3, 5)
        return z == self.region and (r // 2) % 2 == self.half

    def extra(self, z, q, y):
        return 200 * (z == self.region240 and q == self.octant) + 200 * (
            z == self.region and q % 2 == self.half and y % 3 == self.third
        )

    @cache
    def loss(self, z, level, arm, cap, n):
        assert z in (0, 1) and n in (81 - 3 * z, 80, 81)
        qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
        rows = []
        excess = []
        for y in range(9):
            counts = [
                208
                + 240 * (z == 0)
                + 200 * (q % 4 == 1)
                + 200 * (z == 0 and q % 2 == 0)
                + 40 * (q % 2 == 1)
                + 200 * (z == y == 0)
                + self.extra(z, q, y)
                for q in qs
            ]
            rows.append(sorted(max(0, min(a, 800) - cap) for a in counts))
            excess.append(sum(max(0, a - 1000) for a in counts))
        inside, outer = [], []
        for rank in range(1, 5):
            if rank < level:
                inside.append(Q())
                outer.append(Q())
                continue
            width = 2 ** (4 - rank)
            x = sorted(sum(row[width // 2 : width]) for row in rows)
            unit = max(1, width // 2) * (1000 - cap)
            inside.append(Q(x[0], unit))
            outer.append(Q(9 * sum(x[3:]) - (81 - n) * x[-1], (n - 27) * unit))
        extra = Q(9 * sum(excess) - (81 - n) * max(excess), n * len(qs) * (1000 - cap))
        return (tuple(inside), tuple(outer)), extra


def leaves():
    out = {"X": Physical(-1)}
    for q in (0, 1, 2, 4):
        out[str(q)] = Physical(q)
    out["3S"] = Physical(3, 3)
    for z, h, t in product(range(2), repeat=3):
        out[f"3{z}{h}{t}"] = Physical(3, z, h, t)
    return out


def addresses():
    assert all(list(core.mixed).count(m) == 1 for m in (112, 180, 240))
    assert not set(core.retained("313T")) & {112, 180, 240}
    for q in range(8):

        def perm(x):
            return x ^ 8 if q > 4 and x % 8 == 2 * (q % 4) else x

        q0 = perm(2 * q) // 2
        assert q0 in (0, 1, 2, 3, 4)
        assert perm(0) == 0
        for x in range(16):
            assert perm(perm(x)) == x and perm(x) % 8 == x % 8
            for y in range(16):
                for i in range(1, 5):
                    assert ((x - y) % 2**i == 0) == ((perm(x) - perm(y)) % 2**i == 0)

    count = Counter()
    for x, z, h, t in product(range(-1, 8), (0, 1, 3, 5), range(2), range(3)):
        q = x if x <= 4 else x - 4
        key = str(q) if x >= 0 else "X"
        if q == 3:
            key += "S" if z >= 3 else f"{z}{h}{min(t, 1)}"
        count[key] += 1
        leaf = leaves()[key]
        for m, k, region, half in ((180, 12, z, h), (240, 24, 0, q)):
            if half < 0:
                continue
            r = next(
                r
                for r in range(k)
                if r % (k // 3) == (2 * half + (region >= 3)) % (k // 3)
                and r % 3 == region % 3
            )
            assert leaf.admitted(m, r, region)
    assert set(count) == set(leaves()) and sum(count.values()) == 216


def audit(branch, z, level, arm, caps, n):
    assert n in (81 - 3 * z, 80, 81)
    mixed, excess = branch.loss(z, level, arm, caps[0], n)
    qs = [q for q in range(8) if q % (2 ** (level - 1)) == arm]
    grid = []
    for y in range(9):
        row = []
        for q in qs:
            a, b, c = lengths(z, q % 4, y, 1, 0, 1, 0, 0)
            b += Q(q == 0, 7)
            if z == 1 and q == getattr(branch, "q336", None):
                b += Q(1, 7)
            if z == branch.region240 and q == branch.octant:
                a += Q(1, 5)
            if z == branch.region and q % 2 == branch.half and y % 3 == branch.third:
                a += Q(1, 5)
            forbidden = 2 - z + (q % 4 == 1) + (z == 0 and q % 2 == 0)
            row.append((a, entry((a, b, c), caps, z, forbidden)))
        grid.append(row)

    gamma = Q(1000, 1000 - caps[0])
    residual = sorted(gamma * mean([max(Q(), a - 1) for a, _ in row]) for row in grid)
    assert excess == avg(sorted(residual * 9)[:n])

    def discount(a):
        return min(1 - gamma / 5, max(Q(), 1 - gamma * (1 - a)))

    losses = [sorted(discount(a) for a, _ in row) for row in grid]
    for t in range(level, 5):
        width = 2 ** (4 - t)
        bands = [mean(row[width // 2 : width]) for row in losses]
        retained = sorted(bands * 9)[:n]
        assert mixed[0][t - 1] == retained[0]
        assert mixed[1][t - 1] == avg(retained[27:])
        assert 0 <= retained[0] <= avg(retained[27:]) <= 1 - gamma / 5

    high, pure = Counter(), Counter()
    for bits in grid[0][0][1]:
        rows = [sorted((p[bits] for _, p in row), reverse=True) for row in grid]
        for t in range(1 if bits is None else level, 5):
            width = 2 ** (4 - max(t, level))
            left = 0 if bits is None else width // 2
            values = sorted([mean(row[left:width]) for row in rows] * 9)[81 - n :]
            if bits is None:
                pure[t, False] = values[-1]
                pure[t, True] = avg(values)
            else:
                high[t, bits, False] = values[-1]
                high[t, bits, True] = avg(values[:-27])
    assert core.weights(
        z,
        level,
        arm,
        "1010",
        caps,
        n,
        keep70=True,
        boost=True,
        align112=True,
        physical=branch,
    ) == (high, pure)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    addresses()
    verifier.start(*map(Path, sys.argv[1:3]))
    paths = sorted(here.glob("*.gz"))
    prefix = "313T-1010Y-ESL-"
    assert {p.stem for p in paths} == {prefix + k for k in leaves()}
    tests = special = 0
    jobs = {}
    widths = set()
    for path in paths:
        branch = leaves()[path.stem[len(prefix) :]]
        cert = json.load(gzip.open(path))
        count = 0
        for k, _ in cert:
            if k[0] != "p":
                continue
            req, flag = core.request("313T", k, "1010Y", physical=branch)
            if (req, flag) not in jobs:
                jobs[req, flag] = core.compute_price((req, flag))
            count += 1
            special += flag
            z, level, arm = k[1:4]
            if z < 2:
                widths.add((branch, z, level, arm, req[1], len(req[0][0])))
        gap = core.check(
            "313T",
            "1010Y",
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352="S",
            parity448="L",
            physical=branch,
        )
        assert gap > 0
        print(path.stem, count, gap, flush=True)
        tests += count
    print("tests", tests, "special", special)
    print("sets of widths", len(widths))
    for job in widths:
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
