"""Recompute the weighted margin on the reduced domain in (11,0)."""

from pathlib import Path
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from domain110 import shape
from halves339 import check as prev
from halves339.check import Check, rows
from mode0 import speed


def run():
    speed.patch(rows)
    g = shape.labels(rows)
    U = shape.domain(rows)
    X = Check(U, g)
    B = [Check(rows.Domain([x for x in U if x // 2 % 2 == s], 8, 5), g) for s in (0, 1)]
    shape.original_prices(rows, Check, g, X, B)
    assert X.ms == [6682, 8991, 8991, 0, 0, 1152]
    assert [q.ms[:3] for q in B] == [[3756, 5184, 5184], [2926, 3807, 3807]]
    for z, side in ((0, 0), (1, 0), (2, None), (5, None), (0, 1), (1, 1)):
        suffix = "-half1" if side == 1 else ""
        cert = json.load(gzip.open(here / f"region{z}{suffix}.json.gz"))
        f = {30: 1, 42: 2, 60: 1, 66: z}
        b = {28: 0, 40: 1}
        if side is not None:
            b[60] = side
        v = prev.verify(cert, f, b, data=(X, *B), forced=(30, 42, 60))
        print(
            "66 region",
            z,
            "60 half",
            side if side is not None else "free",
            "tests",
            sum(r[0] == "p" for r, t in cert),
            "masks",
            sum(r[0] == "W" for r, t in cert),
            "margin floor at 10^15",
            v * 10**15 // 1,
            flush=True,
        )
        assert v > 0
    print("PASS")


if __name__ == "__main__":
    run()
