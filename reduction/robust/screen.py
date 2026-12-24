"""A lower bound for a trial-division relaxation on the 127-15 placement."""

import argparse
import os
import subprocess as sp
import sys
import tempfile
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parents[1])
    root = parser.parse_args().root.resolve()
    sys.path.insert(0, str(root))
    from reduction.margin import hard, prices

    entries = hard.parse(root / "checks/margins-full.txt")
    [(place, weights)] = [(p, w) for name, p, w in entries if name == "127-15"]
    assert weights == (10000, 0, 10000, 9400, 10000, 10000)
    source = (root / "reduction/dual/lower.cpp").read_text()
    for old, new in [
        ("10000, 0, 8700, 9784, 9570, 8708", ", ".join(map(str, weights))),
        ("if (p * p > 2LL * N * q + 1)", "if (p > 997 || p * p > 2LL * N * q + 1)"),
        ("// isp[i] records primality", "// isp[i] records survival through 997"),
    ]:
        assert source.count(old) == 1
        source = source.replace(old, new)

    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        os.environ["EP273_CACHE"] = work
        (tmp / "prices").write_text(prices.dump(prices.table(place)))
        (tmp / "screen.cpp").write_text(source)
        compiler = os.environ.get("CXX", "c++")
        sp.run(
            [compiler, "-O3", "-std=c++17", "-ftrapv", "screen.cpp", "-o", "screen"],
            cwd=tmp,
            check=True,
        )
        out = sp.check_output(["./screen", "100000000", "541"], cwd=tmp, text=True)
    total = 0
    for line in out.splitlines():
        p, _, _, _, price, cumulative, _ = line.split()
        total += int(price)
        assert total == int(cumulative)
        if int(p) in (503, 509, 521, 541):
            print(p, total)
    assert total == 1242433291378781
    assert F(total, 10**17) > F(12424, 10**6)
    record = (root / "reduction/robust/runlog").read_text().splitlines()
    [early] = [F(s.split()[2]) for s in record if s.startswith("through 97 ")]
    assert F(total, 10**17) > early - F(481, 10**6)
    print("PASS trial division through 997 on 127-15")


if __name__ == "__main__":
    main()
