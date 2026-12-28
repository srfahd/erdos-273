"""Both halves split after removing a class at 96 in region 0 or 1."""

from pathlib import Path
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from quarter389.check import verify, domains, update, core, Check, rows, free
from high389 import prices


def prepare(r):
    U = free(10, 6)
    group = rows.enumerate_labels()
    for m in (36, 72, 96):
        del group[0][0][m]
    assert r % 2 == 0 and r % 3 in (0, 1)
    reduced = [x for x in range(288) if x % 144 in U and x % 96 != r]
    tests = {}
    for l in (1, 2, 3):
        for u in range(2 ** (l - 1)):

            def take(X, a):
                return Check(
                    rows.Domain([x for x in X if (x // 2) % 2 ** (l - 1) == u], a, 2),
                    group,
                )

            c = take(reduced, 5)
            c.V = take(U, 4).V
            sizes = [48 >> (l - 1)] * 2
            if (r // 2) % 2 ** (l - 1) == u:
                sizes[r % 3] -= 3
            assert c.ms[:2] == sizes
            tests[l, u] = c
    assert tests[1, 0].ms[2:] == [0, 8, 0, 12]
    return tests


if __name__ == "__main__":
    assert update is not None
    data = json.load(gzip.open(here / "cert.json.gz"))
    assert set(data) == {"0", "4", "10", "12", "16", "18"}
    K, E = prices.table(update, core)
    for r in sorted(map(int, data)):
        print("96", r, "side", end=" ")
        verify(data[str(r)], 0, K, E, grid=prepare(r), even28=True, trim96=True)
