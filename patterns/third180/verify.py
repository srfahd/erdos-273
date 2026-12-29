"""Price the possible thirds of 180 after removing one row at 486."""

from itertools import product
from pathlib import Path
from fractions import Fraction as Q
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from fine70.replay import core, verifier, corrected
from oct240.confirm import Physical, audit


class Position(Physical):
    """Use the half and third of 180 only. Leave 240 unrestricted."""

    def admitted(self, m, r, z):
        if m == 240:
            return True
        assert m == 180
        return super().admitted(m, r, z)


class Collision(Position):
    """A saving of 1/25 at the even half on the ninth of 270."""

    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        if (z, level, arm) == (0, 2, 0):
            assert n == 81 and self.octant == -1
            assert self.region != 0 or self.third != 0
            assert excess == 0
            excess += Q(40, 9 * (1000 - cap))
        return bands, excess


def address(code, cls=Position):
    return cls(-1, *map(int, code))


def plan():
    for flags in ("ELL", "ELS", "ESL", "ESS"):
        for code in ("100", "101"):
            yield flags, code, "base", "BASE100"
        for h in range(2):
            yield flags, f"0{h}0", "base", f"G1500{h}1"
        for code in ("001", "011", "110", "111", "300"):
            weight = "110" if code == "111" else code
            if weight == "110" and flags[1] == "L":
                yield flags, code, "base", "BASE110"
            else:
                for method in ("H0", "G150", "G270"):
                    name = method
                    if flags == "ESS" and weight in ("110", "300") and method == "G270":
                        name = "G150"
                    yield flags, code, method, name + weight


def partition(rows):
    assert set(here.glob("*/*.gz")) == {
        here / k / (file + ".gz") for k, _, _, file in rows
    }
    for r, third in product(range(12), range(3)):
        z = 3 * (r % 2) + r % 3
        for parity in ("ELL", "ELS", "ESL", "ESS"):
            cases = []
            for k, code, method, _ in rows:
                branch = address(code)
                assert all(
                    branch.admitted(240, s, 3 * (s % 2) + s % 3) for s in range(24)
                )
                if (
                    parity == k
                    and branch.admitted(180, r, z)
                    and (z >= 3 or branch.third == min(third, 1))
                ):
                    cases.append(method)
            assert sorted(cases) in (
                [["base"], ["G150", "G270", "H0"]] if z in (0, 1, 3, 5) else [[]]
            )


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    grid, key = "551D", "1010Y"
    assert 180 in core.mixed and 240 in core.mixed
    rows = list(plan())
    partition(rows)
    widths = set()
    jobs = {}
    tests = doubles = 0
    margins = []
    for flags, code, method, file in rows:
        path = here / flags / (file + ".gz")
        cert = json.load(gzip.open(path))
        branch = address(code, Collision if method == "H0" else Position)
        count = special = 0
        prices = {}
        for row, v in cert:
            if row[0] != "p":
                continue
            req, flag = core.request(grid, row, key, physical=branch)
            count += 1
            special += flag
            z, l, u = row[1:4]
            if z < 2:
                n = len(req[0][0])
                assert n == 81 - z
                widths.add(
                    (
                        address(code) if branch.region == z else address("300"),
                        z,
                        l,
                        u,
                        req[1],
                        n,
                    )
                )
            action = method if z == 0 and method.startswith("G") else "H0"
            job = (req, flag, action)
            if job not in jobs:
                jobs[job] = corrected(req, flag, action, (z, l, u), vertical=True)
            if (req, flag) in prices:
                assert prices[req, flag] == jobs[job]
            prices[req, flag] = jobs[job]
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
        )
        assert count > 0 and margin > 0
        tests += count
        doubles += special
        margins.append(margin)
        print(flags, code, method, file, count, special, margin, flush=True)
    for job in widths:
        audit(*job)
    print("comparisons", len(margins), "tests", tests, "double events", doubles)
    print("sets of widths", len(widths), "price requests", len(jobs))
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
