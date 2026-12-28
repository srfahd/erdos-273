"""Half tests for the six pairs left by the trim at 96."""

import sys, gzip, json
from itertools import product
from pathlib import Path
from collections import Counter

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import prices, core, update, free, Check, rows
from halves339 import check as H


def domains():
    U = free(6, 10)
    groups = rows.enumerate_labels()
    del groups[2][0][28]
    for m in (36, 72, 96):
        del groups[0][0][m]

    def make(A):
        return [A] + [
            rows.Domain([x for x in A if x // 2 % 2 == s], A.I, A.J) for s in (0, 1)
        ]

    # Select a representative with the right widths. Its residue geometry
    # will not be used for any pure price.
    widths = {0: [128] * 9, 1: [128] * 9, 3: [48] * 3, 5: [40] * 6 + [24] * 3}
    left = Counter(
        {(z, z % 3 + 3 * j): n for z, w in widths.items() for j, n in enumerate(w)}
    )
    V = rows.Domain([], 8, 3)
    for x in range(6912):
        k = 3 * (x % 2) + x % 3, x % 27
        if left[k]:
            V.append(x)
            left[k] -= 1
    assert not any(left.values())
    out = []
    for A, R in zip(make(V), make(U)):
        test = Check(A, groups)
        test.V = Check(R, groups).V
        out.append(test)
    assert out[0].ms == [1152, 1152, 0, 144, 0, 312]
    return out


def run():
    assert update is not None
    H.K, H.E = prices.table(update, core)
    data = domains()
    region = {30: 0, 42: 1, 60: 1, 66: 1, 70: 0, 88: 0, 100: 0}
    forest = json.load(gzip.open(here / "cert.json.gz"))
    assert set(forest) == {"0"} and set(forest["0"]) == {"0", "1"}
    for side in (0, 1):
        cert = forest["0"][str(side)]
        assert cert and all(r[0] in ("p", "H", "d0", "d1") for r, v in cert)
        for k, v in cert:
            if k[0] == "p":
                assert k[-1].count(28) == 1
                k[-1].remove(28)
        binary = {40: 0, 60: side}
        margin = H.verify(cert, region, binary, data=data, forced=())
        assert margin > 0
        print(
            side,
            sum(r[0] == "p" for r, v in cert),
            len(cert),
            margin * 10**15 // 1,
            flush=True,
        )
    print("PASS")


if __name__ == "__main__":
    run()
