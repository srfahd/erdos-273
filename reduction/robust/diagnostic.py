"""Fresh Monte Carlo comparison of two early bounds for one placement."""

import argparse
import os
import sys
import tempfile
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIALS, SEED, CAP = 1 << 20, 12715, 1536


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parents[1])
    root = parser.parse_args().root.resolve()
    sys.path.insert(0, str(root))
    from reduction.margin import early, hard, middle, prices, run, small

    entries = hard.parse(root / "checks/margins-full.txt")
    [(place, weights)] = [(p, w) for name, p, w in entries if name == "127-15"]
    assert weights == (10000, 0, 10000, 9400, 10000, 10000)
    assert early.DEFAULT == (148, 149, 152, 147, 161, 159, 157, 160)
    fixed = run.rest(early.DEFAULT)
    assert fixed == F(507, 10**6)
    record = (HERE / "runlog").read_text().splitlines()
    [new] = [F(s.split()[2]) for s in record if s.startswith("through 97 ")]
    assert new > F(1287, 100000)

    with tempfile.TemporaryDirectory() as work:
        os.environ["EP273_CACHE"] = work
        table = prices.table(place)
        print("127-15 trials", TRIALS, "seed", SEED, "cap", CAP, "jobs 1", flush=True)
        sample = middle.sample(trials=TRIALS, seed=SEED, target=CAP, jobs=1)
        value, error = middle.estimate(sample, table, weights)
        old = small.bound(place, weights) - early.cost(table, weights)

    print(f"101..200000 estimate {value:.9f} standard error {error:.9f}")
    print(f"Fixed charges {float(fixed):.9f}")
    for label, amount in (("Reference", old), ("Row-dependent", new)):
        margin = float(amount - fixed) - value
        print(f"{label} through 97 {float(amount):.9f} estimated margin {margin:+.9f}")
    print(f"Change {float(new - old):+.9f}")
    print("Statistical diagnostic for one placement only")


if __name__ == "__main__":
    main()
