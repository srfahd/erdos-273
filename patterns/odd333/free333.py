"""Restrict 198 and 330 in 333T-1111 with 352 small, without a digit of 60."""

import gzip, json, sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd333.confirm import partition, core, verifier, shapes, audit, Fixed


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired"}
    partition()
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("333T")
    jobs = {}
    widths = set()
    gaps = []
    tests = special = 0
    for code in ("010", "110", "111", "300"):
        b = Fixed(-1, *map(int, code))
        for name in (("N",) if code == "010" else ("N", "YN")):
            key = "1111N" if name == "N" else "1111Y"
            cert = json.load(gzip.open(here / (name + ".gz")))
            count = double = 0
            for row, v in cert:
                if row[0] != "p":
                    continue
                count += 1
                req, flag = job = core.request("333T", row, key, physical=b)
                double += flag
                z, l, u = row[1:4]
                if z < 2:
                    n = len(req[0][0])
                    assert n == 81
                    widths.add((b, z, l, u, req[1], n))
                if job not in jobs:
                    jobs[job] = core.compute_price(job)
            margin = core.check(
                "333T",
                key,
                cert,
                jobs,
                verifier.B,
                keep70=True,
                boost=True,
                parity112="E",
                parity352="S",
                parity448=None,
                physical=b,
                tail_grid=True,
                outside330=name == "YN",
            )
            assert margin > 0 and count
            tests += count
            special += double
            gaps.append(margin)
            print(code, name, count, double, margin, flush=True)
    for job in widths:
        audit(*job)
    assert len(gaps) == 7
    print("comparisons", len(gaps), "tests", tests, "double events", special)
    print("widths", len(widths), "requests", len(jobs), "minimum", min(gaps))
    print("PASS")


if __name__ == "__main__":
    run()
