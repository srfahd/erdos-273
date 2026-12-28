"""Trim a free point selected by 96 in region 5 of the (6,10) comparison."""

from check import Without, core, prices, free, fits, here, update
from choice389.lift import test
from itertools import product
from math import gcd, lcm
import gzip, json


class Trimmed(Without):
    def make(self, *args):
        z, v, w = super().make(*args)
        if z == 5:
            i = self.obs.index(96)
            assert v[i] == (core.S + 95) // 96
            v[i] = (core.S + 143) // 144
        return z, v, w


def geometry():
    P = free(6, 10)
    hits = {}
    for a, b in product((6, 30), range(72)):
        Q = free(a, b)
        if not fits(P, Q):
            continue
        # Both odd regions must remain full. On the even side the 8-point
        # region has a unique possible source, so only its subset changes.
        assert Q[3:] == P[3:]
        assert all(test(P[j], Q[j]) for j in (0, 2))
        exceptions = []
        for r in range(10, 96, 12):
            if r % 16 == 2:
                continue
            R = Q[1]
            V = sum(R, ())
            assert len(V) in (8, 9)
            ok = False
            for x in V if len(V) == 9 else (None,):
                D = tuple(tuple(y for y in row if x != y) for row in R)
                if not test(P[1], D):
                    continue
                assert sorted(map(len, D)) == [2, 3, 3]
                if sum((y - r) % gcd(96, 144) == 0 for y in sum(D, ())) <= 2:
                    ok = True
                    break
            if not ok:
                exceptions.append(r)
        hits[a, b] = exceptions
        assert exceptions == (
            [r for r in range(10, 96, 12) if r % 8 == 6] if b in (10, 34, 58) else []
        )
    assert (
        lcm(96, 144) == 288
        and len(hits) == 86
        and sum(not v for v in hits.values()) == 80
    )
    print("Pairs forcing 28", 80)
    for (a, b), residues in hits.items():
        if residues:
            print(a, b, "remaining at 96", residues)


def run():
    assert update is not None
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / "cut96.json.gz"))
    r = Trimmed()
    for z in (0, 1):
        fixed = {
            10: 0,
            40: 0,
            30: 0,
            42: 1,
            22: 0,
            60: z,
            66: 1,
            70: 0,
            88: 0,
            96: 5,
            100: 0,
        }
        print(z, *r.test(forest.pop(str(z)), fixed), flush=True)
    assert not forest
    geometry()
    print("PASS")


if __name__ == "__main__":
    run()
