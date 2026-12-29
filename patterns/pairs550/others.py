"""Transfer the quarter comparison to grids with no deletions in region 0."""

from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
from mark import Mark, core, audit
from replay import verifier, audit as ordinary

here = Path(__file__).resolve().parent


def cases(grid):
    d = here / "others" / grid
    yield "H1", None, d / "H1.gz"
    yield "Q1", Mark(-1), d / "Q1.gz"
    for z, h, t in [(3, 0, 0), *product(range(2), repeat=3)]:
        file = "Q3"
        if z == 3 and grid == "553D":
            file = "small"
        if z == h == 1:
            file = "odd"
        yield f"Q3-{z}{h}{t}", Mark(-1, z, h, t, 3), d / (file + ".gz")


def partition(plan):
    assert set(name for name, _, _ in plan if not name.startswith("Q3")) == {"H1", "Q1"}
    for r, t in product(range(12), range(3)):
        z = 3 * (r % 2) + r % 3
        assert sum(
            name.startswith("Q3")
            and b.admitted(180, r, z)
            and (z >= 3 or b.third == min(t, 1))
            for name, b, _ in plan
        ) == int(z in (0, 1, 3, 5))
    for _, b, _ in plan:
        if b is not None:
            assert all(b.admitted(240, r, 3 * (r % 2) + r % 3) for r in range(24))


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = []
    widths = set()
    basic = set()
    prices = {}
    tests = double = 0
    key = "1110Y"
    for grid in ("331D", "553D", "335D"):
        plan = list(cases(grid))
        partition(plan)
        for tag, b, path in plan:
            cert = json.load(gzip.open(path))
            count = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                req, flag = job = core.request(grid, row, key, physical=b)
                if job not in prices:
                    prices[job] = core.compute_price(job)
                count += 1
                double += flag
                z, l, u = row[1:4]
                if z < 2:
                    n = len(req[0][0])
                    assert n == 81 - int(grid == "331D" and z == 1)
                    if b is None:
                        basic.add((z, l, u, key[:4], req[1], n, True))
                    else:
                        widths.add((b, z, l, u, req[1], n))
            gap = core.check(
                grid,
                key,
                cert,
                prices,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352="S",
                parity448="L",
                physical=b,
                short_row="H1" if tag == "H1" else None,
                tail_grid=True,
            )
            assert gap > 0 and count
            gaps.append(gap)
            tests += count
            print(grid, tag, path.stem, count, gap, flush=True)
    for job in basic:
        ordinary(*job)
    for job in widths:
        audit(*job)
    print("comparisons", len(gaps), "tests", tests, "double events", double)
    print(
        "ordinary widths",
        len(basic),
        "marked widths",
        len(widths),
        "minimum",
        min(gaps),
    )
    print("PASS")


if __name__ == "__main__":
    run()
