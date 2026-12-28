"""Check the transfer on all exceptions to the parity theorem for 28."""

from itertools import product
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.lift import free, fits


def run():
    P = free(10, 6)
    count = exceptions = 0
    for a, b in product(range(36), range(72)):
        Q = free(a, b)
        good = fits(P, Q)
        assert good == (a not in (6, 30) and all(t % 6 not in (3, 5) for t in (a, b)))
        if good:
            count += 1
            assert Q[3:] == P[3:]
            extra = b in (6, 30) or (a % 12 == 10 and b % 24 == 22 and (a - b) % 9 != 0)
            exceptions += extra
    print("Pairs", count, "including class28 exceptions", exceptions)
    assert count == 1056 and exceptions == 50
    print("PASS")


if __name__ == "__main__":
    run()
