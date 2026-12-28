"""Exact half tests for the three paths with 70 in its small parity."""

from pathlib import Path
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import core, update, free, Check, rows
from halves339 import check as H
from high389 import prices

if not __debug__:
    raise RuntimeError("Enable assertions")


def run():
    H.K, H.E = core.K, core.E = prices.table(update, core)
    U = free(10, 6)
    groups = rows.enumerate_labels()
    for m in (36, 72):
        del groups[0][0][m]
    data = [
        Check(A, groups)
        for A in [U]
        + [rows.Domain([x for x in U if x // 2 % 2 == s], U.I, U.J) for s in (0, 1)]
    ]
    assert data[0].ms == [24, 24, 0, 4, 0, 6] and all(
        x.ms[:2] == [12, 12] for x in data[1:]
    )
    half = json.load(gzip.open(here / "split.gz"))
    seen = set()
    for key, cert in sorted(half.items()):
        path, bits = key.split("-")
        assert path in ("0100130", "0100133", "0101130") and bits in (
            "00",
            "01",
            "10",
            "11",
        )
        labels = dict(zip((30, 42, 22, 60, 66, 70, 88), map(int, path)))
        binary = {28: 0, 40: int(bits[0]), 60: int(bits[1])}
        assert cert and all(r[0] in ("p", "H", "d0", "d1") for r, v in cert)
        v = H.verify(cert, labels, binary, data=data, forced=())
        print(
            key,
            sum(k[0] == "p" for k, w in cert),
            len(cert),
            v * 10**15 // 1,
            flush=True,
        )
        assert v > 0
        seen.add(key)
    for path in ("0100130", "0100133", "0101130"):
        print(
            path,
            "remaining",
            [b for b in ("00", "01", "10", "11") if path + "-" + b not in seen],
        )
    print("PASS")


if __name__ == "__main__":
    run()
