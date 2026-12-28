"""Audit mixed, high and pure bands after actual list deletions."""

import gzip, json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
from check import files, core as check
from full331.audit import audit


def run():
    from itertools import product
    from loss0100.confirm import key as assign

    tuples = []
    for args in product(*([(0, 1, 3, 5)] * 5 + [(0, 3)])):
        x, y, z, d, e, f = args
        if {x, y} == {3, 5} and d < 2:
            cut = assign(*args)
            assert cut == f"{x}{y}X" and 96 in check.retained(cut)
            assert 108 not in check.retained(cut) and 162 not in check.retained(cut)
            assert 486 in check.retained(cut)
            if cut == sys.argv[1]:
                tuples.append(args)
    assert len(set(tuples)) == 64
    addresses = {r for r in range(24) if 3 * (r % 2) + r % 3 in (0, 1)}
    assert addresses == {6 * k + r for k in range(4) for r in (0, 4)}
    print(
        "assignments with 96 large",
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
