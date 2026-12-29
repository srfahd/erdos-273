"""Position 000 at 180 with 198, 330, 378 and 396 in region 1."""

from dataclasses import dataclass
from functools import cache, partial
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd1111T.verify import (
    core,
    verifier,
    grids,
    form,
    Mark,
    physical,
    ordinary,
    original,
    restrict,
    key,
    shapes,
)

sys.path.insert(0, str(here.parent / "pairs550"))
import finish
from g333.same import prices as both
from fine70.replay import corrected


@dataclass(frozen=True)
class Branch(Mark):
    mode: str = "B"

    @property
    def fractional(self):
        return self.mode == "F"

    @cache
    def loss(self, z, l, u, cap, n):
        bands, excess = super().loss(z, l, u, cap, n)
        if self.mode == "H" and z == 0 and core.inside(1, l, u):
            assert n == 81 and not excess and self.octant == -1
            excess = core.Q(40, 2 ** (3 - l) * (1000 - cap))
        return bands, excess


def widths(z, l, u, orient, caps, n, *args, **kwargs):
    if not z:
        return ordinary(z, l, u, orient, caps, n, *args, **kwargs)
    assert z == 1 and orient == "1111" and kwargs["align112"]
    b = kwargs["physical"]
    return physical(l, u, caps, n, -1, -1, True, -1, b.q336, b.fractional)


@cache
def rates(pair, pos, mode):
    req, flag = pair
    if mode == "J":
        return corrected(req, flag, "G150", pos)
    if mode == "S":
        return both(req, flag, pos)
    if mode == "F":
        return finish.price(req, flag, pos, "G")
    assert mode in ("B", "H")
    return core.compute_price(pair)


def rows():
    for g in grids:
        for path in sorted((here / g).glob("*.gz")):
            flags, modes, u = path.stem.split("-")
            assert flags in ("E", "EL", "ES", "ELL", "ELS", "ESL", "ESS")
            assert modes in ("B", "HJS", "F")
            octants = {
                "A": (None,),
                "X": (-2,),
                "E": (0, 2, 4, 6),
                "0": (0,),
                "2": (2, 6),
                "4": (4,),
            }
            for mode, q in product(modes, octants[u]):
                b = Branch(-1, 0, 0, 0, q, mode)
                assert mode == "F" or u == "A"
                assert mode == "B" or g != "330T"
                yield g, path, flags, b


def cover(plan):
    count = 0
    for g, r, a, c, d in product(grids, (-2, 0, 2, 4, 6), "LS", "LS", "HJSF"):
        match = [
            b
            for grid, path, flags, b in plan
            if g == grid
            and ("E" + a + c).startswith(flags)
            and b.mode in ("B", d)
            and b.q336 in (None, r)
        ]
        deferred = g == "331T" and a == "S" and c == "L" and d == "F" and r != -2
        assert len(match) == 1 - int(deferred), (g, r, a, c, d, match)
        if deferred:
            continue
        count += 1
    for b in set(r[-1] for r in plan):
        for x in range(48):
            z = 3 * (x % 2) + x % 3
            assert b.admitted(180, x % 12, z) == (z == 0 and x % 4 == 0)
            q = (x // 2) % 8
            assert b.admitted(240, x % 24, z)
            if b.q336 is not None and b.q336 == (q if z == 1 and not q % 2 else -2):
                assert b.admitted(336, x % 24, z)
    print("cells", count)


def evaluate(g, path, flags, b, checks):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = doubles = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        pos = tuple(row[1:4])
        z, l, u = pos
        pair = core.request(g, row, key, physical=b)
        fees = rates(pair, pos, b.mode)
        assert jobs.setdefault(pair, fees) == fees
        req, flag = pair
        tests += 1
        doubles += flag
        if z == 0 and checks is not None:
            checks.add(
                (
                    Branch(b.octant, 0, 0, 0, None, "F" if b.fractional else "B"),
                    z,
                    l,
                    u,
                    req[1],
                    len(req[0][0]),
                )
            )
    p, r = flags.ljust(3, "A")[1:]
    m = core.check(
        g,
        key,
        cert,
        jobs,
        verifier.B,
        keep70=True,
        boost=True,
        parity112="E",
        physical=b,
        tail_grid=True,
        parity352=p if p != "A" else None,
        parity448=r if r != "A" else None,
    )
    assert m > 0 and tests > 0
    print(
        g,
        flags,
        b.mode,
        b.q336 if b.q336 is not None else "all",
        tests,
        doubles,
        m,
        flush=True,
    )
    return tests, doubles, m


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert "--cross" not in sys.argv or "--fast" in sys.argv
    assert finish.core is core and core.low is original and core.weights is ordinary
    assert key == "1111Y"
    verifier.start(*map(Path, sys.argv[1:3]))
    for g in grids:
        shapes(g)
    plan = list(rows())
    cover(plan)
    paths = {r[1] for r in plan}
    assert paths == set(here.glob("*/*.gz"))
    checks = set()
    core.low = partial(restrict, locations={330: "1", 378: "1", 396: "1"})
    core.weights = widths
    try:
        results = [evaluate(*row, checks) for row in plan]
    finally:
        core.low = original
        core.weights = ordinary
    for job in checks:
        form.audit(*job)
    print(
        "files",
        len(paths),
        "comparisons",
        len(results),
        "tests",
        sum(r[0] for r in results),
        "double events",
        sum(r[1] for r in results),
    )
    print(
        "region 0 audits",
        len(checks),
        "region 1 widths",
        physical.cache_info().misses,
        "minimum",
        min(r[2] for r in results),
    )
    print("PASS")


if __name__ == "__main__":
    run()
