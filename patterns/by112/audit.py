"""Audit mixed, high and pure bands after actual list deletions."""

import gzip, json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
from check import files, core as check, here
from full331.audit import audit


def run(root=here):
    jobs = set()
    paths = files(sys.argv[1], root)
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
