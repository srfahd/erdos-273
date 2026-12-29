"""Check the remaining large-region case of orientation 100 with unrestricted 448."""

import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from large100F.verify import audit, core, grids, shapes, verifier

key = "1000Y"


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    verifier.start(*map(Path, sys.argv[1:3]))
    gaps, jobs, widths = {}, {}, set()
    tests = double = 0
    for g in grids:
        shapes(g)
        labels = [*core.mixed, *core.retained(g)]
        assert labels.count(198) == labels.count(270) == 1
        for parity in (("A",) if g == "330T" else ("L", "S")):
            path = here / f"{g}-{key}-{parity}.gz"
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
                parity352=None if parity == "A" else parity,
                tail_grid=True,
            )
            assert v > 0
            gaps[g, parity] = v
            tests += count
            print(g, key, parity, count, v, flush=True)
    assert len(gaps) == len(list(here.glob("*.gz"))) == 17
    for job in sorted(widths):
        audit(*job)
    print("files", len(gaps), "tests", tests, "double events", double)
    print("widths", len(widths), "minimum", min(gaps.values()))
    print("PASS")


if __name__ == "__main__":
    run()
