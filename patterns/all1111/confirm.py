"""Recheck F and S on both D grids and extend the ELL comparison to ELS."""

from pathlib import Path
from itertools import product
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
root = here.parent
sys.path.insert(0, str(root))
from g333.confirm import core, verifier, Fixed, finish, partition, shapes, digits, audit
from g333.same import prices as together
from full331.audit import audit as regular
from verify import leaves


def compare(grid, flags, path, widths, b=None, suffix="", mode="plain"):
    key = "1111" + suffix
    cert = json.load(gzip.open(path))
    jobs = {}
    tests = double = weight = 0
    units = flags.ljust(3, "A")
    a, c, d = (None if x == "A" else x for x in units)
    for row, v in cert:
        if row[0] != "p":
            continue
        pos = tuple(row[1:4])
        z, l, u = pos
        req, flag = job = core.request(grid, row, key, physical=b)
        if z < 2:
            n = len(req[0][0])
            assert n == 81
            if b is None:
                widths[0].add((z, l, u, key[:4], req[1], n, a == "E"))
            else:
                base = Fixed(-1, b.region, b.half, b.third)
                bands, excess = base.loss(z, l, u, req[1][0], n)
                if mode == "H" and z == 0 and core.inside(1, l, u):
                    assert excess == 0
                    excess = core.Q(
                        40 * sum(q % 4 == 1 for q in range(u, 8, 2 ** (l - 1))),
                        2 ** (4 - l) * (1000 - req[1][0]),
                    )
                assert b.loss(z, l, u, req[1][0], n) == (bands, excess)
                widths[1].add((base, z, l, u, req[1], n))
        if mode == "same":
            value = together(req, flag, pos)
        elif mode == "J":
            value = finish.corrected(req, flag, "G150", pos, vertical=False)
        else:
            value = finish.price(req, flag, pos, mode)
        assert jobs.setdefault(job, value) == value
        tests += 1
        double += flag
        weight += v
    assert tests > 0 and weight > 0
    margin = core.check(
        grid,
        key,
        cert,
        jobs,
        verifier.B,
        keep70=True,
        boost=True,
        parity112=a,
        parity352=c,
        parity448=d,
        physical=b,
        tail_grid=True,
    )
    assert margin > 0
    return margin, tests, double


def els():
    from g333.confirm import Hit

    for b, suffix, code in leaves():
        name = code if suffix else code[:2]
        path = root / "lift331" / f"ELL-{name}.gz"
        if code not in ("000", "110", "111"):
            yield code, "plain", path, b, suffix
            continue
        yield code, "H", path, Hit(-1, *map(int, code)), suffix
        j = root / "g333" / f"J-ELL-{name}.gz"
        yield code, "J", j, b, suffix
        if code == "000":
            yield code, "same", j, b, suffix
        else:
            yield code, "G", root / "g333" / "G-ELL-11.gz", b, suffix


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert core is finish.core
    partition()
    digits()
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps = []
    widths = set(), set()
    files = set()
    for grid, letter in product(("333D", "555D"), "FS"):
        shapes(grid)
        path = here / f"{grid}-1111-{letter}.gz"
        files.add(path)
        res = compare(grid, letter, path, widths)
        print(path.stem, *res, flush=True)
        gaps.append(res)
    assert set(here.glob("*.gz")) == files
    for code, mode, path, b, suffix in els():
        res = compare("333D", "ELS", path, widths, b, suffix, mode)
        print("333D-1111-ELS", code, mode, path.stem, *res, flush=True)
        gaps.append(res)
    for jobs, method in zip(widths, (regular, audit)):
        for job in jobs:
            method(*job)
    assert len(gaps) == 18
    print(
        "comparisons",
        len(gaps),
        "tests",
        sum(t for m, t, d in gaps),
        "double events",
        sum(d for m, t, d in gaps),
    )
    print("sets of widths", *map(len, widths), "minimum", min(m for m, t, d in gaps))
    print("PASS")


if __name__ == "__main__":
    run()
