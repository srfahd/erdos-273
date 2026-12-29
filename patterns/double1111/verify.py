"""Exact comparisons in orientation 1111 for both 551D and 550T."""

import gzip, json, sys
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

from form import Fixed, core, verifier, audit, here


def leaves():
    for z, h in product(range(2), repeat=2):
        for t in range(1 + z):
            yield Fixed(-1, z, h, t), "", f"{z}{h}{t}"
    for suffix in "NY":
        yield Fixed(-1, 3, 0, 0), suffix, "S" + suffix


def partition():
    for r, T, X, in1 in product(range(12), range(3), range(9), range(2)):
        z = 3 * (r % 2) + r % 3
        assert sum(
            branch.admitted(180, r, z)
            and (z != 1 or branch.third == (T != X % 3))
            and (not suffix or (suffix == "Y") == bool(in1))
            for branch, suffix, _ in leaves()
        ) == int(z in (0, 1, 3, 5))
    for branch, _, _ in leaves():
        assert all(branch.admitted(240, r, 3 * (r % 2) + r % 3) for r in range(24))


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
    for grid, flags in product(("550T", "551D"), ("ELL", "ESL")):
        for branch, suffix, code in leaves():
            file = code if suffix else code[:2]
            path = here / grid / f"{flags}-{file}.gz"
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
                    assert n == 81 - int((grid == "551D") == bool(z))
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
            )
            assert count > 0 and margin > 0
            print(grid, flags, code, count, special, margin, flush=True)
            margins.append(margin)
            tests += count
            doubles += special
    assert files == set(here.glob("*/*.gz"))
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
