"""Counts by largest prime, using the activation program's sorted charges."""

from fractions import Fraction as F
from pathlib import Path
from bisect import bisect_right
from itertools import accumulate
import os
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
S = 10**17
R = F(2584390525807429963970871432601, 28460490127321448448000000000000)
EARLY = F(8622674315347804 + 2403302570162712, 2**57)
ALL_PAIRS = F(71942201459625, 10**16)
# Summands from the same high.cpp run as the 173 row in ALL_PAIRS.
HIGH = {
    int(q): int(v)
    for line in (HERE.parent / "high.txt").read_text().splitlines()[3:]
    for q, v in [line.split()]
    if 10000 <= int(q) <= 1000000
}
assert ALL_PAIRS == F(41742673742379 + 30199527717246, 10**16)


def check_inputs():
    root = HERE.parents[2]
    pair = (root / "checks/pairs-combined.txt").read_text().splitlines()
    fields = pair[1].split()
    assert int(fields[1]) == 173 and F(fields[7]) == ALL_PAIRS
    fields = pair[2].split()
    assert F(fields[1]) == R and F(fields[3]) + F(fields[4]) == EARLY
    assert "173 30199527717246" in (HERE.parent / "high.txt").read_text().splitlines()


def calculate(charges):
    check_inputs()
    assert len(charges) == 1336346 and all(v > 145000000 for v in charges)
    assert sum(v - 145000000 for v in charges) == 523121280833100
    assert all(x >= y for x, y in zip(charges, charges[1:]))
    sums = list(accumulate(charges, initial=0))
    assert sums[1292213] == 710395033374227
    tails = {
        int(q): F(int(z), 10**30)
        for line in (HERE / "placement.txt").read_text().splitlines()
        if line.startswith("change ")
        for _, q, z in [line.split()]
    }
    print(
        "Q backup_cut tail_numerator_1e30 target_1e17 required sum_previous_1e17 next_1e17"
    )
    for q in sorted(tails):
        if not 10000 <= q <= 1000000:
            continue
        hi = min(x for x in HIGH if x >= q)
        spare = R - EARLY - ALL_PAIRS + F(HIGH[hi], 10**16) - tails[q]
        target = (spare * S).numerator // (spare * S).denominator
        assert target >= 0 and F(target, S) < spare
        n = bisect_right(sums, target)
        assert 1 <= n <= len(charges)
        assert F(sums[n - 1], S) < spare <= F(sums[n], S)
        print(q, hi, int(tails[q] * 10**30), target, n, sums[n - 1], charges[n - 1])


def regenerate():
    # Instrument a temporary copy immediately after the charges are sorted.
    # This leaves the original computation and its source file intact.
    marker = "  sort(large.begin(), large.end(), greater<I>());"
    source = (HERE.parent / "activation.cpp").read_text()
    assert source.count(marker) == 1
    source = source.replace(
        marker, marker + '\n  for (auto v : large) cout << v << "\\n";'
    )
    with TemporaryDirectory() as work:
        tmp = Path(work)

        def compile_cpp(src, out):
            subprocess.run(
                [
                    os.environ.get("CXX", "c++"),
                    "-O3",
                    "-std=c++17",
                    "-ftrapv",
                    str(src),
                    "-o",
                    str(out),
                ],
                check=True,
            )

        (tmp / "costs.cpp").write_text(source)
        compile_cpp(HERE.parent / "cell.cpp", tmp / "cell")
        compile_cpp(tmp / "costs.cpp", tmp / "costs")
        tables = subprocess.run([tmp / "cell"], capture_output=True, check=True)
        assert tables.stderr == (HERE.parents[1] / "test/prices.txt").read_bytes()
        rows = subprocess.check_output(
            [tmp / "costs"], input=tables.stdout + tables.stderr
        )
        return [int(z) for z in rows.splitlines() if z.isdigit()]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    calculate(regenerate())
