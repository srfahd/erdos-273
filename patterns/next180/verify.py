"""Repeat the nine-position comparison with the depth-sensitive tail bound."""

from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from third180.verify import (
    Position,
    Collision,
    address,
    core,
    verifier,
    corrected,
    audit,
)


def parities(grid):
    return ("ELL", "ELS", "ESL") if grid == "335D" else ("ELL", "ELS", "ESL", "ESS")


def plan(grid):
    for parity in parities(grid):
        for code in ("100", "101"):
            yield parity, code, "base", "BASE100"
        for h in range(2):
            weight = (
                f"BASE0{h}0"
                if grid == "335D" or (grid, parity, h) == ("331D", "ESL", 1)
                else f"G1500{h}1"
            )
            yield parity, f"0{h}0", "base", weight
        for code in ("001", "011", "110", "111", "300"):
            for method in ("H0", "G150", "G270"):
                yield parity, code, method, method + ("110" if code == "111" else code)


def partition(grid, rows):
    assert set((here / grid).glob("*.gz")) == {
        here / grid / (parity + "-" + file + ".gz") for parity, _, _, file in rows
    }
    for r, third in product(range(12), range(3)):
        z = 3 * (r % 2) + r % 3
        for parity in parities(grid):
            cases = []
            for k, code, method, _ in rows:
                branch = address(code)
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
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    verifier.start(*map(Path, sys.argv[1:3]))
    grid, key = sys.argv[3], "1010Y"
    assert grid in ("331D", "553D", "335D")
    rows = list(plan(grid))
    partition(grid, rows)
    widths = set()
    jobs = {}
    tests = doubles = 0
    margins = []
    for flags, code, method, file in rows:
        path = here / grid / (flags + "-" + file + ".gz")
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
                assert n == 81 - int(grid == "331D" and z == 1)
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
            job = req, flag, action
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
            tail_grid=True,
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
