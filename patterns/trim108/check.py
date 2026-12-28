"""Both 96 and 108 reserved on the original even parity."""

from pathlib import Path
import gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from quarter389.check import core, update, free, Check, rows, verify
from high389 import prices

from lift import check_grid


def grid(r, s):
    U = free(10, 6)
    points = [x for x in range(864) if x % 144 in U and x % 96 != r and x % 108 != s]
    groups = rows.enumerate_labels()
    for m in (36, 72, 96, 108):
        del groups[0][0][m]
    ans = {}
    for l in (1, 2, 3):
        for u in range(1 << (l - 1)):
            V = rows.Domain([x for x in points if (x // 2) % (1 << (l - 1)) == u], 5, 3)
            ans[l, u] = Check(V, groups)
            assert ans[l, u].ms[:2] == [144 >> (l - 1)] * 2
    check_grid(ans, 3 + r % 3, 3 + s % 3)
    return ans


if __name__ == "__main__":
    data = json.load(gzip.open(here / "cert.json.gz"))
    assert set(data) == set("27_3 27_23 11_3 11_23".split())
    K, E = prices.table(update, core)
    for key, cert in sorted(data.items()):
        r, s = map(int, key.split("_")[:2])
        print(key, end=" ")
        verify(cert, 0, K, E, grid=grid(r, s), even28=True, trim96=True)
    print("PASS")
