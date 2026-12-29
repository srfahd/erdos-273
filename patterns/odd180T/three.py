"""Conditional digit and placement consequences when 180 lies in region 1 in 333T."""

from dataclasses import dataclass
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd180T import verify as first
from odd180T.verify import Q, core, verifier, base

grid = "333T"


@dataclass(frozen=True)
class Mark(first.Mark):
    rule: str = "none"
    quarter: int = -1

    def extra(self, z, q, y):
        return super().extra(z, q, y) + 8 * (z == 0 and self.rule in ("even", "odd"))

    def loss(self, z, level, arm, cap, n):
        bands, excess = super().loss(z, level, arm, cap, n)
        if z != 0:
            return bands, excess
        assert n == 81
        gain = 0
        # The inherited H0 uses H1 on the entire intersection and H0 in the even-half test.
        if self.rule == "both":
            gain = 80 if level == 1 else 40 * int(level == 3 and arm % 2 == 0)
        elif self.rule == "octant" and self.quarter % (2 ** (level - 1)) == arm:
            gain = 200
        elif self.rule == "even":
            gain = (
                160
                if level == 1 or (level, arm) == (2, 0)
                else 80 * int(level == 3 and arm % 2 == 0)
            )
        elif self.rule == "odd":
            gain = 80 * int(level == 1 or (level, arm) == (2, 1))
        return bands, excess + Q(gain, 9 * 2 ** (4 - level) * (1000 - cap))


def modified(z, *args, **kwargs):
    if z == 0:
        return base.ordinary(z, *args, **kwargs)
    return first.modified(z, *args, **kwargs)


def restrict(cut, k, L, *args, **kwargs):
    (branch,) = (item for item in args if isinstance(item, Mark))
    charge = first.restrict(cut, k, L, *args, **kwargs)
    assert 240 in base.unrestricted and 750 in base.unrestricted
    if branch.rule in ("outside750", "even", "odd"):
        fees = [sum(L[pos, 750] for pos in core.positions(6, r)) for r in range(6)]
        best = max(fees[1:]) if branch.rule == "outside750" else fees[0]
        charge -= Q(max(fees) - best, core.S)
    if branch.rule in ("outside240", "octant", "even", "odd"):
        fees = [sum(L[pos, 240] for pos in core.positions(24, r)) for r in range(24)]
        if branch.rule == "outside240":
            best = max(fees[r] for r in range(24) if r % 6 != 0)
        else:
            assert branch.quarter in range(4)
            best = max(
                fees[r] for r in range(24) if r % 6 == 0 and r % 8 == 2 * branch.quarter
            )
        charge -= Q(max(fees) - best, core.S)
    assert charge >= 0
    return charge


def plan():
    for suffix in base.strings:
        yield suffix, "G150", "child", -1, -1, "F"
        if suffix == "ESL":
            for col in (-2, *range(8)):
                yield suffix, "H0", "both", -1, col, "B" + str(col % 2)
        else:
            yield suffix, "H0", "both", -1, -1, "B"
        yield suffix, "G270", "outside240", -1, -1, "P"
        yield suffix, "G270", "outside750", -1, -1, "R"
        for quarter in (0, 1, 2):
            yield suffix, "G270", "octant", quarter, -1, "P"
        yield suffix, "G270", "even", 3, -1, "E"
        for col in (-2, *range(8)):
            yield suffix, "G270", "odd", 3, col, "O" + str(col % 2)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    base.shapes(grid)
    paths = set()
    results = []
    try:
        core.low = restrict
        core.weights = modified
        for suffix, method, rule, quarter, col, name in plan():
            path = here / grid / (suffix + "-" + name + ".gz")
            paths.add(path)
            row = []
            for third in (0, 1):
                branch = Mark(-1, 1, 1, third, method, col, rule, quarter)
                n, d, g = first.evaluate(grid, branch, suffix, path)
                row.append(g)
                results.append((n, d, g))
            print(grid, suffix, method, rule, quarter, col, n, d, *row, flush=True)
    finally:
        core.low = base.original_low
        core.weights = base.ordinary
    assert paths == set((here / grid).glob("*.gz"))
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
