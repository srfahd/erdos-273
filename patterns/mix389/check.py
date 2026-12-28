"""Half tests for a branch at (10,34) with five pure labels removed."""

import sys, gzip, json
from itertools import product
from pathlib import Path
from collections import Counter

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import prices, core, update, free, Check, rows
from halves339 import check as H


def domains():
    U = free(10, 34)
    groups = rows.enumerate_labels()
    for m in (36, 72, 96, 108, 192, 256, 768):
        del groups[0][0][m]

    def make(A):
        return [A] + [
            rows.Domain([x for x in A if x // 2 % 2 == s], A.I, A.J) for s in (0, 1)
        ]

    # Select a representative with the right widths. Its residue geometry
    # will not be used for any pure price.
    widths = {0: [128] * 9, 1: [128] * 9, 3: [47] * 5, 5: [34] * 3 + [18] * 3}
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
    assert out[0].ms == [1152, 1152, 0, 235, 0, 156]
    return out


def run():
    assert update is not None
    H.K, H.E = prices.table(update, core)
    data = domains()
    region = {30: 0, 42: 1, 60: 0, 66: 1, 70: 0, 88: 0}
    forest = json.load(gzip.open(here / "cert.json.gz"))
    for side in (0, 1):
        tree = forest.pop(str(side))
        used = set()
        for bits in product("01", "01", "013", "013"):
            (prefix,) = (k for k in tree if "".join(bits).startswith(k))
            used.add(prefix)
        assert used == set(tree)
        for k, cert in sorted(tree.items()):
            assert cert and all(r[0] in ("p", "H", "d0", "d1") for r, v in cert)
            branch = dict(region)
            binary = {28: 0, 40: side}
            for m, code in zip((60, 88, 100, 112), map(int, k)):
                if code == 3:
                    assert m in (100, 112)
                    branch[m] = 3
                else:
                    branch[m] = 0
                    binary[m] = code
            margin = H.verify(cert, branch, binary, data=data, forced=())
            assert margin > 0
            print(
                side,
                k or "*",
                sum(r[0] == "p" for r, v in cert),
                len(cert),
                margin * 10**15 // 1,
                flush=True,
            )
    assert not forest


if __name__ == "__main__":
    run()
