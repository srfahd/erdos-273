"""Audit 81-row bands after all possible counts of row deletions."""

from collections import Counter
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
if sys.argv[1:] != ["shared"]:
    raise SystemExit("Use cross.py shared")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from more210.widths import audit
from more70.check import core, expand, grids, leaves


def run():
    jobs = set()
    counts = Counter()
    cuts = grids()
    keys = leaves()
    placements = 0
    files = sorted(here.glob("*/*.gz"))
    assert {p.stem for p in files} == {f"{c}-{k}" for c in cuts for k in keys}
    assert len(files) == len(cuts) * len(keys)
    for path in files:
        cut, key = path.stem.split("-")
        placements += cuts[cut] * keys[key]
        with gzip.open(path) as stream:
            for k, v in json.load(stream):
                counts[k[0]] += 1
        for k, v in expand(path):
            if k[0] != "p":
                continue
            z, l, u = k[1:4]
            req, flag = core.request(cut, k, key)
            assert flag == (z == 1 and 2000 <= 7 * (1000 - k[5]))
            counts["special"] += flag
            if z >= 2:
                continue
            n = len(req[0][0])
            assert req[0] == ((256 >> l,) * n, 5)
            jobs.add((z, l, u, key[:4], req[1], n))
    print("placements", placements, "files", len(files), flush=True)
    print("records", sorted(counts.items()))
    print("sets of widths", len(jobs), flush=True)
    for args in sorted(jobs):
        audit(*args)
    print("PASS")


if __name__ == "__main__":
    run()
