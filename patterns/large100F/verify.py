"""Price 270 in the large regions for orientation 100, retaining all parities at 352 and 448."""

import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from extend355.confirm import audit, core, shapes, verifier


grids = ("330T", "331T", "333D", "333T", "335T", "551T", "553T", "555D", "555T")


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps, jobs, widths = {}, {}, set()
    tests = double = 0
    for g in grids:
        shapes(g)
        labels = [*core.mixed, *core.retained(g)]
        assert labels.count(198) == labels.count(270) == 1
        for key in ("1001", "1000N"):
            path = here / f"{g}-{key}.gz"
            cert = json.load(gzip.open(path))
            count = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                count += 1
                job = core.request(g, row, key)
                req, flag = job
                if job not in jobs:
                    jobs[job] = core.compute_price(job)
                z, l, u = row[1:4]
                double += flag
                if z < 2:
                    widths.add((z, l, u, key[:4], req[1], len(req[0][0]), True))
            assert count > 0
            v = core.check(
                g,
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                tail_grid=True,
            )
            assert v > 0
            gaps[g, key] = v
            tests += count
            print(g, key, count, v, flush=True)
    for job in sorted(widths):
        audit(*job)
    print("files", len(gaps), "tests", tests, "double events", double)
    print("widths", len(widths), "minimum", min(gaps.values()))
    print("PASS")


if __name__ == "__main__":
    run()
