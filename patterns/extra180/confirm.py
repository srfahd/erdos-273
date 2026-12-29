"""The other three choices of parities with 112 in the half of 28."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd180.confirm import (
    core,
    verifier,
    Branch,
    audit,
    basic_audit,
    mixed,
    price,
    overlapping,
)

grid, key = "550T", "1010Y"


class Free(Branch):
    # No restriction or physical term for 240.
    def admitted(self, m, r, z):
        assert self.octant == -1
        return m == 240 or super().admitted(m, r, z)


def partition(flags, mode):
    base = f"{grid}-{key}-{flags}-{mode}"
    if mode == "G150" or mode == "H0" and flags != "ESL":
        return [(base, None, here / (base + ".gz"))]
    found = Counter()
    for z, h, t, same in product((0, 1, 3, 5), range(2), range(3), range(2)):
        if z in (3, 5):
            loc = code = "X"
            branch = Free(-1, 3)
        else:
            code = f"{z}{h}"
            loc = code + str(min(t, 1))
            branch = Free(-1, z, h, min(t, 1))
            if flags == "ESL" and loc in ("001", "011"):
                if mode == "H0" or loc == "001":
                    code = loc
                else:
                    loc += "-G" if same else "-D"
                    if same:
                        code = "011-G"
        path = here / (base + "-" + code + ".gz")
        a = next(j for j in range(12) if j % 4 == 2 * h + (z >= 3) and j % 3 == z % 3)
        assert branch.admitted(180, a, z)
        assert all(branch.admitted(240, r, 3 * (r % 2) + r % 3) for r in range(24))
        found[base + "-" + loc, branch, path] += 1
    assert len(found) == (10 if (flags, mode) == ("ESL", "G270") else 9)
    assert sum(found.values()) == 48
    return sorted(found)


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    if "--cross" in sys.argv:
        assert "--fast" in sys.argv
    overlapping()
    verifier.start(*map(Path, sys.argv[1:3]))
    jobs = {}
    widths = set()
    basic = set()
    paths = set()
    margins = []
    total = special = 0
    for flags, mode in product(("ELL", "ELS", "ESL"), ("H0", "G150", "G270")):
        for label, branch, path in partition(flags, mode):
            paths.add(path)
            cert = json.load(gzip.open(path))
            prices = {}
            count = weight = 0
            saving = Q()
            for row, v in cert:
                if row[0] != "p":
                    continue
                z, l, u = pos = tuple(row[1:4])
                req, flag = core.request(grid, row, key, physical=branch)
                if z < 2:
                    n = len(req[0][0])
                    assert n == 80 + z
                    if branch is None:
                        basic.add((z, l, u, key[:4], req[1], n, True))
                    else:
                        widths.add((branch, z, l, u, req[1], n))
                twice = label.endswith("-G")
                job = req, flag, mode, pos, twice
                if job not in jobs:
                    jobs[job] = (
                        mixed(req, flag, pos, twice)
                        if mode == "G270"
                        else price(req, flag, mode, pos)
                    )
                if (req, flag) in prices:
                    assert prices[req, flag] == jobs[job]
                prices[req, flag] = jobs[job]
                if label.endswith("-D") and z == 0 and core.inside(1, l, u):
                    saving += v * Q(8 * 40, 24 * 81 * (1000 - req[1][0]))
                if (
                    mode == "H0"
                    and branch is not None
                    and (branch.region, branch.half, branch.third) != (0, 0, 0)
                    and pos == (0, 2, 0)
                ):
                    assert branch.octant == -1
                    saving += v * Q(8 * 80, 24 * 81 * (1000 - req[1][0]))
                count += 1
                special += flag
                weight += v
            assert weight > 0
            try:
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
                    short_row="H0" if mode == "H0" and branch is None else None,
                    tail_grid=True,
                )
            except AssertionError as error:
                ((which, gap),) = error.args
                assert which == key and gap < 0 and saving > 0
                margin = (gap + saving) * 10**15 // weight
            assert margin > 0, (label, margin)
            print(label, count, margin, flush=True)
            margins.append(margin)
            total += count
    assert paths == set(here.glob("*.gz"))
    print("files", len(paths), "comparisons", len(margins))
    print("tests", total, "double events", special)
    print("widths", len(widths) + len(basic), "minimum", min(margins))
    for job in basic:
        basic_audit(*job)
    for job in widths:
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
