"""Reparse the twelve certificates, with exact fractions and per-region assignments."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.confirm import domain, tables, request, task, check
from high389.confirm import revised


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    B = revised(note, update)
    D = domain(10, 6)
    prefixes = "000 003 0100 01013 01015 0103 0105 013 03 05 3 5".split()
    records = {
        tag: json.load(gzip.open(here / ("k_" + tag + ".json.gz"))) for tag in prefixes
    }
    jobs = {request(k, D) for cert in records.values() for k, v in cert if k[0] == "p"}
    bank = {r: task(r) for r in sorted(jobs, key=lambda y: y[1:])}
    for key in prefixes:
        cert = records[key]
        opts = {10: (0, 1), 28: (3, 5), 40: (0, 1)}
        fixed = {}
        for m, j in zip([30, 42, 22, 66, 60], map(int, key)):
            if m == 22:
                opts[m] = (0, 1) if j == 0 else (3, 5)
            else:
                fixed[m] = j
        print(key, check(D, fixed, cert, B, bank, placements=opts), flush=True)
    print("PASS")


if __name__ == "__main__":
    run()
