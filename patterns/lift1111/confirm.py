"""Exact comparisons in orientation 1111 for 553D."""

import gzip, json, sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "double1111"))
from verify import core, verifier, partition, leaves, audit, Fixed
from extend355.confirm import shapes

here = Path(__file__).resolve().parent


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    partition()
    verifier.start(*map(Path, sys.argv[1:3]))
    assert all(m in core.mixed for m in (180, 198, 240, 270))
    prices = {}
    widths = set()
    files = set()
    tests = doubles = 0
    margins = []
    grid = "553D"
    shapes(grid)
    for flags in ("ELL", "ESL"):
        for branch, suffix, code in leaves():
            file = code if suffix else code[:2]
            src = (
                here
                if file in ("00", "11", "SY")
                else here.parent / "double1111" / "551D"
            )
            path = src / f"{flags}-{file}.gz"
            files.add(path)
            cert = json.load(gzip.open(path))
            key = "1111" + suffix
            count = special = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                req, flag = job = core.request(grid, row, key, physical=branch)
                if job not in prices:
                    prices[job] = core.compute_price(job)
                count += 1
                special += flag
                z, l, u = row[1:4]
                if z < 2:
                    n = len(req[0][0])
                    assert n == 81
                    shape = branch if z == branch.region else Fixed(-1, 3, 0, 0)
                    widths.add((shape, z, l, u, req[1], n))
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
                tail_grid=True,
            )
            assert count > 0 and margin > 0
            print(grid, flags, code, count, special, margin, flush=True)
            margins.append(margin)
            tests += count
            doubles += special
    assert len(files) == 12 and {p for p in files if p.parent == here} == set(
        here.glob("*.gz")
    )
    for job in widths:
        audit(*job)
    print(
        "files",
        len(files),
        "comparisons",
        len(margins),
        "tests",
        tests,
        "double events",
        doubles,
    )
    print("sets of widths", len(widths), "price requests", len(prices))
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
