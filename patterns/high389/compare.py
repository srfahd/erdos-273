"""Compare the assembled per-cell bounds in both orders of calculation."""

import sys
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
import prices, confirm


def run(note, update):
    data = (note / "early" / "early.txt").read_bytes()
    assert (
        sha256(data).hexdigest()
        == "79a759d87d62c584ddc5b01aa74db81646076386caa2e9ef9c80c37f16706054"
    )
    rows = data.splitlines()[1:]
    old = (note / "outerx" / "high.txt").read_bytes().splitlines()[1:]
    outer = [list(map(int, row.split())) for row in old]
    early = [list(map(int, r.split())) for r in rows]
    T = [tuple(r[:5]) for r in early]
    assert T == [tuple(r[:5]) for r in outer]
    m = SimpleNamespace(
        T=T, K0=[r[5] - r[6] for r in early], K1=[r[5] - r[6] for r in outer]
    )
    k, e = prices.table(update, m)
    h, f = confirm.revised(note, update)
    assert e == f and k == [h[i] for i in T]
    print("Ordinary with error", sum(prices.ordinary(update, m)[0]) + e)
    print("Deducted", sum(prices.saving(update)))
    print("Cells", len(k), "with error", sum(k) + e, "common error", e)
    print("PASS")


if __name__ == "__main__":
    run(*map(Path, sys.argv[1:3]))
