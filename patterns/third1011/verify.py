"""Reduce the two symmetric T tuples to the common-digit branch in 010."""

from itertools import product
from pathlib import Path
from fractions import Fraction as Q
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from bothD.confirm import shapes, verifier, core, audit
from double1111 import form
from pure576.first import price
from fine70.replay import virtual

key = "1011Y"


class Mark(form.Fixed):
    half60 = 0


class Credit(Mark):
    def loss(self, z, l, u, cap, n):
        bands, excess = super().loss(z, l, u, cap, n)
        assert n == 81 and not excess
        if z == 0:
            assert self.region == 0
            qs = [q for q in range(8) if q % (2 ** (l - 1)) == u]
            count = sum(q % 4 == 1 if self.half else q % 2 == 0 for q in qs)
            excess = Q(40 * count, 3 * len(qs) * (1000 - cap))
        return bands, excess


def plan():
    yield "out", "E", "plain"
    for code in ("100", "101", "110", "111", "300"):
        yield code, "E", "plain"
    for code, flags, mode in product(
        ("000", "010"), ("ELL", "ELS", "ESL", "ESS"), ("H", "G150", "G180")
    ):
        if (code, mode) != ("010", "G180"):
            yield code, flags, mode


def partition():
    for r, T, X, b, c in product(range(12), range(3), range(9), "LS", "LS"):
        z = 3 * (r % 2) + r % 3
        methods = []
        for code, flags, method in plan():
            if code == "out" or not ("E" + b + c).startswith(flags):
                continue
            branch = Mark(-1, *map(int, code))
            if branch.admitted(180, r, z) and (z != 1 or branch.third == (T != X % 3)):
                methods.append(method)
        expected = []
        if z in (1, 3, 5):
            expected = ["plain"]
        elif z == 0:
            expected = ["H", "G150"] if r % 4 == 2 else ["H", "G150", "G180"]
        assert methods == expected
    assert [row for row in plan() if row[0] == "out"] == [("out", "E", "plain")]


def run(grid):
    assert grid in ("333T", "555T")
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    partition()
    verifier.start(*map(Path, sys.argv[1:3]))
    assert core is form.core
    shapes(grid)
    checks = set()
    files = set()
    totals = []
    for code, flags, mode in plan():
        branch = (
            None
            if code == "out"
            else (Credit if mode == "H" else Mark)(-1, *map(int, code))
        )
        path = here / grid / f"{code}-{flags}.gz"
        files.add(path)
        cert = json.load(gzip.open(path))
        cnt = d = 0
        jobs = {}
        for row, v in cert:
            if row[0] != "p":
                continue
            cnt += 1
            z, l, u = row[1:4]
            req, flag = pair = core.request(grid, row, key, physical=branch)
            d += flag
            sixths = (
                3 if not z and mode == "G180" and l >= 2 and u % 2 == branch.half else 0
            )
            fee = price(pair, sixths, False)
            if (
                z == 0
                and mode == "G150"
                and req[1][0]
                <= min(
                    448 + 200 * (q % 2 == 0) + 40 * (q % 2) + 200 * (q % 4 == 1)
                    for q in range(8)
                    if q % (2 ** (l - 1)) == u
                )
            ):
                ep = virtual(req, "G150")
                fee = {m: (3 * v + ep[m] + 3) // 4 for m, v in fee.items()}
            assert jobs.setdefault(pair, fee) == fee
            if z < 2:
                assert len(req[0][0]) == 81
                mark = (
                    None
                    if branch is None
                    else Mark(-1, *map(int, code if branch.region == z else "300"))
                )
                checks.add((mark, z, l, u, req[1]))
        b, c = flags.ljust(3, "A")[1:]
        m = core.check(
            grid,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            parity352=b if b != "A" else None,
            parity448=c if c != "A" else None,
            physical=branch,
            outside330=not branch,
            inside330=bool(branch),
            tail_grid=True,
        )
        assert m > 0 and cnt > 0
        print(grid, code, flags, mode, cnt, d, m, flush=True)
        totals.append((cnt, d, m))
    assert files == set((here / grid).glob("*.gz"))
    for mark, z, l, u, caps in checks:
        if mark is None:
            audit(z, l, u, key[:4], caps, 81, True)
        else:
            form.audit(mark, z, l, u, caps, 81)
    assert len(files) == 14 and len(totals) == 26
    print(
        "files",
        len(files),
        "comparisons",
        len(totals),
        "tests",
        sum(t[0] for t in totals),
        "double events",
        sum(t[1] for t in totals),
    )
    print("widths", len(checks), "minimum", min(t[-1] for t in totals))
    print("PASS")


if __name__ == "__main__":
    run(sys.argv[3])
