"""Restrict 198, 330, 336 and 448 in the two T assignments."""

from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd333.confirm import core, verifier, Mark, shapes, audit, partition
from full331.audit import audit as regular


def plan():
    for g in ("333T", "555T"):
        yield g, "YN", "all", "-"
    for code in ("010", "100", "101", "300"):
        yield "333T", "N", code, "-"
    yield "333T", "N", "000", "448S"
    yield "333T", "N", "000", "out"
    for code in ("110", "111"):
        yield "333T", "N2", code, "out"
    yield "555T", "N", "000", "-"
    for code in ("010", "100", "101"):
        yield "555T", "N2", code, "-"
    for mode in ("448S", "out"):
        yield "555T", "N2", "all", mode


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    assert all(m in core.mixed for m in (112, 180, 198, 240, 270, 330, 420, 352, 448))
    widths = set(), set()
    prices = {}
    partition()
    assert 336 in core.mixed
    assert {p.stem for p in here.glob("*.gz")} == {
        grid + "-" + tag for grid, tag, _, _ in plan()
    }
    total = special = 0
    gaps = []
    for grid, tag, code, mode in plan():
        path = here / (grid + "-" + tag + ".gz")
        shapes(grid)
        key = "1111Y" if tag == "YN" else "1111N"
        pos = (-1, -1, -1) if code == "all" else tuple(map(int, code))
        branch = (
            None
            if code == "all" and mode != "out"
            else Mark(-1, *pos, -2 if mode == "out" else None)
        )
        if branch is not None:
            for r in range(24):
                z = 3 * (r % 2) + r % 3
                if code == "all":
                    assert branch.admitted(180, r % 12, z)
                if mode == "out":
                    assert branch.admitted(336, r, z) == (z != 1 or r % 4 != 0)
                assert branch.admitted(240, r, z)
        count = double = 0
        with gzip.open(path) as f:
            cert = json.load(f)
        for k, v in cert:
            if k[0] != "p":
                continue
            count += 1
            req, flag = job = core.request(grid, k, key, physical=branch)
            double += flag
            if job not in prices:
                prices[job] = core.compute_price(job)
            z, l, u = k[1:4]
            if z < 2:
                n = len(req[0][0])
                assert n == 81
                if branch is not None:
                    widths[1].add((branch, z, l, u, req[1], n))
                else:
                    widths[0].add((z, l, u, key[:4], req[1], n, True))
        margin = core.check(
            grid,
            key,
            cert,
            prices,
            verifier.B,
            keep70=True,
            boost=True,
            parity112="E",
            physical=branch,
            tail_grid=True,
            outside330=tag == "YN",
            parity448="S" if mode == "448S" else None,
        )
        assert count and margin > 0
        gaps.append(margin)
        total += count
        special += double
        print(path.stem, code, mode, count, double, margin, flush=True)
    for jobs, method in zip(widths, (regular, audit)):
        for job in jobs:
            method(*job)
    assert len(gaps) == 16
    print(
        "comparisons",
        len(gaps),
        "tests",
        total,
        "double events",
        special,
        "requests",
        len(prices),
    )
    print(
        "ordinary widths",
        len(widths[0]),
        "marked widths",
        len(widths[1]),
        "minimum",
        min(gaps),
    )
    print("PASS")


if __name__ == "__main__":
    run()
