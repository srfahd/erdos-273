"""Recheck a grid with splits on 112, 352 and 448."""

from collections import Counter
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "by112"))
import check as verifier
from full331.audit import audit

core = verifier.core


def decode(path):
    cut, key, *suffix = path.stem.split("-")
    (codes,) = suffix or ["A"]
    assert key in verifier.leaves()
    assert 1 <= len(codes) <= 3 and all(c in "ALS" for c in codes[1:])
    assert codes[0] in ("ALSEF" if key[0] == "1" else "ALS")
    return cut, key, tuple(None if c == "A" else c for c in codes.ljust(3, "A"))


short = {"330D", "550D"}
exceptions = {
    **{
        g: {"1010Y-ESL", "1010Y-ESS", "1110Y-ELL", "1110Y-ESL", "1110Y-ESS"}
        for g in short
    },
    "333W": {"1010Y-ESL", "1010Y-ESS"},
    "555W": {"1010Y-ESL", "1010Y-ESS"},
    "313T": {"1010Y-ESL", "1010Y-ESS", "1111-ESL"},
    "353T": {"1010Y-E" + b + c for b, c in product("LS", repeat=2)},
}


last_five = {"333O", "555O", "333U", "555U", "333V"}


def files(grid):
    assert grid in short | last_five | {
        f"{x}{x}{z}W" for x in (3, 5) for z in (1, 3, 5)
    } | {f"{x}{y}{z}T" for x in (3, 5) for y in (1, 8 - x) for z in (1, 3, 5)}
    paths = sorted((here / grid).glob("*.gz"))
    counts = Counter()
    for path in paths:
        cut, key, flags = decode(path)
        assert grid == cut
        for args in product("EFS", "LS", "LS"):
            if all(
                p is None or p == a or (p == "L" and a in "EF")
                for p, a in zip(flags, args)
            ):
                counts[key, args] += 1
    assert counts == Counter(
        (key, args)
        for key in verifier.leaves()
        for args in product("EFS", "LS", "LS")
        if key + "-" + "".join(args) not in exceptions.get(grid, set())
    )
    return paths


def shapes(grid):
    x, y, r = map(int, grid[:3])
    tail = grid[-1]
    near = tail in "UV"
    far = tail in "TD"
    small = tail in "TWV"
    for z in (0, 1, 3, 5):
        (w, j), fees = core.geometry(grid, z, 1, 0)
        assert not {108, 162, 486, 96} & set(fees)
        assert (256 in fees) == (not small)
        assert (192 in fees) == (not (near or far))
        assert set(fees) == set(core.retained(grid)) and j == 5
        full = {0: [128] * 81, 1: [128] * 81, 3: [48] * 27 + [16] * 27, 5: [48] * 54}[z]
        removed = 9 * (x == z) + 3 * (y == z) + (r == z)
        loss = (
            int(small and z > 1)
            + 8 * (z == 8 - x)
            + 4 * (near and z == x)
            + 4 * (far and z == 8 - x)
        )
        assert w == tuple(v - loss for v in full[removed:])
        if z == 0:
            assert len(w) == 81 - (grid in short)
        if z == 1:
            assert 77 <= len(w) <= 81


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired"}
    grid = sys.argv[3]
    paths = files(grid)
    shapes(grid)
    print(
        "grid",
        grid,
        "files",
        len(paths),
        "orientation and address cases",
        14 * 3 * 4 - len(exceptions.get(grid, set())),
        flush=True,
    )
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = {}
    tests = special = 0
    widths = set()
    for p in paths:
        cut, key, (first, second, third) = decode(p)
        cert = json.load(gzip.open(p))
        jobs = {}
        count = 0
        for row, v in cert:
            if row[0] != "p":
                continue
            count += 1
            req, flag = core.request(cut, row, key)
            special += flag
            if (req, flag) not in jobs:
                jobs[req, flag] = core.compute_price((req, flag))
            z, l, u = row[1:4]
            if z < 2:
                n = len(req[0][0])
                widths.add((z, l, u, key[:4], req[1], n, first == "E"))
        margin = core.check(
            cut,
            key,
            cert,
            jobs,
            verifier.B,
            keep70=True,
            boost=True,
            parity112=first,
            parity352=second,
            parity448=third,
            extra44=grid not in short,
            large256=grid[-1] in "OU",
            one192=grid[-1] == "O",
        )
        assert margin > 0
        gaps[p.stem] = margin
        tests += count
        print(p.stem, count, margin, flush=True)
    print(
        "tests",
        tests,
        "special",
        special,
        "minimum",
        min(gaps, key=gaps.get),
        min(gaps.values()),
    )
    print("sets of widths", len(widths), "with aligned 112", sum(w[-1] for w in widths))
    for job in sorted(widths):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
