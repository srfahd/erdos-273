"""Directed lower bound on a particular Jensen upper estimate for 127-15."""

import argparse
import os
import subprocess as sp
import sys
import tempfile
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
RANGES = (
    (101, 503, 150000, 700000),
    (509, 997, 30000, 50000),
    (1009, 1999, 15000, 50000),
)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parents[1])
    parser.add_argument(
        "--audit-only",
        action="store_true",
        help="cross-check three primes by direct convolution",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    sys.path.insert(0, str(root))
    from reduction.margin import hard, prices

    entries = hard.parse(root / "checks/margins-full.txt")
    [(place, weights)] = [(p, w) for name, p, w in entries if name == "127-15"]
    assert weights == (10000, 0, 10000, 9400, 10000, 10000)

    total = 0
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        os.environ["EP273_CACHE"] = work
        (tmp / "prices").write_text(prices.dump(prices.table(place)))
        compiler = os.environ.get("CXX", "c++")
        sp.run(
            [
                compiler,
                "-O3",
                "-std=c++17",
                "-ftrapv",
                str(HERE / "partition.cpp"),
                "-o",
                "partition",
            ],
            cwd=tmp,
            check=True,
        )
        if args.audit_only:
            sp.run(
                [
                    compiler,
                    "-O3",
                    "-std=c++17",
                    "-ftrapv",
                    str(HERE / "direct.cpp"),
                    "-o",
                    "direct",
                ],
                cwd=tmp,
                check=True,
            )
        for start, end, divisors, smooth in RANGES:
            if args.audit_only:
                end = start
            out = sp.check_output(
                ["./partition", str(divisors), str(end), str(smooth), str(start)],
                cwd=tmp,
                text=True,
            )
            if args.audit_only:
                ref = sp.check_output(["./direct", str(start)], cwd=tmp, text=True)
                q, d, n, lower = map(int, ref.split())
                q0, d0, n0, first, _ = map(int, out.split())
                assert (q, d, n) == (q0, d0, n0) and q == start
                assert 0 <= lower - 10 * first <= 11200
                print("audit", q, d, n, lower, lower - 10 * first, flush=True)
                continue
            subtotal = 0
            for line in out.splitlines():
                p, _, _, cost, cumulative = map(int, line.split())
                assert start <= p <= end
                subtotal += cost
                assert cumulative == subtotal
            total += subtotal
            print(start, end, subtotal, total, flush=True)
    if args.audit_only:
        return
    record = (root / "reduction/robust/runlog").read_text().splitlines()
    [early] = [F(s.split()[2]) for s in record if s.startswith("through 97 ")]
    assert F(total, 10**17) > early - F(481, 10**6)
    print("PASS divisor splitting on 127-15")


if __name__ == "__main__":
    main()
