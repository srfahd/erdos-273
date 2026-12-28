"""Audit mixed, high and pure bands after actual list deletions."""

import gzip, json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
from check import files, core as check, modulus
from full331.audit import audit


def run():
    from itertools import product
    from loss0100.confirm import key as assign

    tuples = []
    for args in product(*([(0, 1, 3, 5)] * 5 + [(0, 3)])):
        x, y, z, d, e, f = args
        if modulus == 96 and {x, y} == {3, 5} and d < 2:
            cut = assign(*args)
            assert cut == f"{x}{y}X" and 96 in check.retained(cut)
            assert 108 not in check.retained(cut) and 162 not in check.retained(cut)
            assert 486 in check.retained(cut)
            if cut == sys.argv[1]:
                tuples.append(args)
        if y < 2 and (x if modulus == 108 else d) < 2:
            cut = assign(*args)
            if cut in ("0S", "10", "11", "1S") and cut == sys.argv[1]:
                assert cut == str(y) + ("S" if z >= 3 else str(z))
                retained = set(check.retained(cut))
                assert 108 in retained and 96 in retained and 162 not in retained
                assert (486 in retained) == (z >= 3)
                for side in (0, 1):
                    assert len(check.geometry(cut, side, 1, 0)[0][0]) == 81 - 3 * (
                        side == y
                    ) - (side == z)
                tuples.append(args)
    assert len(set(tuples)) == (128 if sys.argv[1] in ("0S", "1S") else 64)
    addresses = {r for r in range(24) if 3 * (r % 2) + r % 3 in (0, 1)}
    assert addresses == {6 * k + r for k in range(4) for r in (0, 4)}
    if modulus == 108:
        addresses = {r % 12 for r in addresses}
        assert addresses == {0, 4, 6, 10}
    print(
        f"assignments with {modulus} large",
        len(tuples),
        "binary and ternary addresses",
        len(addresses),
    )
    jobs = set()
    paths = files(sys.argv[1])
    assert paths
    tests = special = 0
    for path in paths:
        cut, key, *suffix = path.stem.split("-")
        for k, _ in json.load(gzip.open(path)):
            if k[0] != "p":
                continue
            req, flag = check.request(cut, k, key)
            tests += 1
            special += flag
            z, l, u = k[1:4]
            if z < 2:
                jobs.add((z, l, u, key[:4], req[1], len(req[0][0])))
    print("files", len(paths), "tests", tests, "special", special, flush=True)
    print("sets of widths", len(jobs), flush=True)
    for job in sorted(jobs):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
