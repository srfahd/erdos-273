"""Price 540 on region zero in 333T when 280 uses the common digit."""

from dataclasses import dataclass
from functools import cache
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from child280T import verify as parent
from child280T.verify import Q, Branch, base, core, key, limits, mixed, price2

grid = "333T"


@dataclass(frozen=True)
class Case(Branch):
    half540: int = -1
    ninth540: int = -1

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 200 * (
            z == 0 and q % 2 == self.half540 and y == self.ninth540
        )

    @cache
    def loss(self, z, level, arm, cap, n):
        bands, excess = base.Position.loss(self, z, level, arm, cap, n)
        assert n == 81
        if z or self.method != "other":
            return bands, excess
        assert excess == 0 and self.ninth540 > 0
        qs = [q for q in range(8) if q % 2 ** (level - 1) == arm]
        if self.half540 == 0:
            credit = 56 * sum(q % 2 == 0 for q in qs)
        else:
            assert self.ninth540 == 2
            credit = 96 * sum(q in (1, 3, 5) for q in qs)
        return bands, Q(credit, 9 * len(qs) * (1000 - cap))


def low(g, k, L, *args, **kwargs):
    (branch,) = (item for item in args if isinstance(item, Case))
    assert 540 in base.unrestricted
    charge = parent.low(g, k, L, *args, **kwargs)
    fees = [sum(L[pos, 540] for pos in core.positions(12, r)) for r in range(12)]
    return charge - Q(max(fees) - fees[6 * branch.half540], core.S)


@cache
def combined(pair, deep):
    if not deep:
        return core.compute_price(pair)
    req, flag = pair
    assert not flag and deep in (1, 2, 4, 5)
    first, second = price2(req, False, ""), price2(req, True, "G")
    return {k: ((6 - deep) * first[k] + deep * second[k] + 5) // 6 for k in mixed}


def evaluate(branch, flags, path):
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = special = 0
    for row, v in cert:
        if row[0] != "p":
            continue
        z, l, u = row[1:4]
        pair = core.request(grid, row, key, physical=branch)
        tests += 1
        special += pair[1]
        deep = 0
        if z == 0:
            deep = 4 if l >= 2 and u % 2 else 1
            if branch.method == "extra" and l >= 2 and u % 2 == branch.half540:
                deep += 1
        cost = combined(pair, deep)
        assert jobs.setdefault(pair, cost) == cost
    margin = core.check(
        grid,
        key,
        cert,
        jobs,
        base.verifier.B,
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
    base.verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    for z in range(2):
        assert core.geometry(grid, z, 1, 0)[0][0] == (128,) * 81
    old = base.grid, core.weights, core.low
    paths = set()
    results = []
    try:
        base.grid, core.weights, core.low = grid, limits, low
        for tag, h, ninths, method in (
            ("EY", 0, (0,), "same"),
            ("OT", 1, (0, 1), "same"),
            ("EG", 0, (1, 2), "extra"),
            ("EF", 0, (1, 2), "other"),
            ("OF", 1, (2,), "other"),
        ):
            for b, c in product("LS", repeat=2):
                flags = "E" + b + c
                path = here / f"{tag}-{flags}.gz"
                paths.add(path)
                margins = []
                for t in ninths:
                    branch = Case(3, 0, 1, 1, method, None, "0", -1, -1, h, t)
                    n, d, m = evaluate(branch, flags, path)
                    margins.append(m)
                    results.append((n, d, m))
                print(grid, tag, flags, n, d, *margins, flush=True)
    finally:
        base.grid, core.weights, core.low = old
    assert paths == set(here.glob("*.gz")) and len(paths) == 20 and len(results) == 32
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
    print("minimum", min(r[2] for r in results))
    print("PASS")


if __name__ == "__main__":
    run()
