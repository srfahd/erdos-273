"""Integrate the shortened target intervals and enumerate physical addresses."""

from functools import cache
from fractions import Fraction as F
import sys, json, gzip
from pathlib import Path

src = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(src))
import pair555T.check as p


def direct(z, q, j, s, y, d, e, f):
    m0 = F(1, 5) + F(1, 125)
    if z == 0:
        m0 += F(1, 5) + F(1, 25)
        if j == 0:
            m0 += F(1, 5)
    elif q % 2:
        m0 += F(1, 5)
    if q % 4 == 1:
        m0 += F(1, 5)
    if q % 4 == 3:
        m0 += F(1, 25)
    b0 = (
        int(not q % 2)
        + int(z == 1) * (1 + int(not (j % 3)))
        + int(s != "s" and q % 8 == 0)
    )
    c0 = 1 + int(z == 1) * (1 + int(j % 3 == y)) + int(s != "s" and str(q % 4) == s[0])
    return value(m0, b0, c0, z, F(d, 1000), F(e, 1000), F(f, 1000))


@cache
def value(m, b, c, z, d, e, f):
    E = lambda p, t, j: max(0, F(j, p) - t) / (1 - t)
    full = 1 - min(1 - F(1, 5) / (1 - d), max(0, m - d) / (1 - d))
    # Enumerate compliant ordered lengths by suppressing one or two intervals explicitly.
    length = F(1, 5) / (1 - d)
    bound = max(0, d - m)
    t0 = max(F(1, 25), F(1, 5) - bound) / (1 - d)
    t1 = max(F(1, 25), F(1, 5) - max(0, bound - F(4, 25))) / (1 - d) if z else 0
    assert 0 <= t0 <= length <= full and 0 <= t1 <= length
    U = E(7, e, b)
    V = E(11, f, c)
    W = E(11, f, c + 1)

    def saving(c0):
        v = E(11, f, c0)
        s = F(0)
        # Exact integral on [0, full] with ordinary 5*11, shortened 5*7.
        last = 0
        for t in sorted([t0, t1, z * length, full]):
            s += (t - last) * (
                v * E(7, e, b + int(t <= t0) + int(t <= t1))
                + U * E(11, f, c0 + int(t <= z * length))
                - U * v
            )
            last = t
        return s

    def drop(F0):
        return U * length * z * (E(11, f, F0 + 1) - E(11, f, F0))

    k = saving(c)
    diff = saving(c + 1) - k
    safer = diff - (drop(c + 1) - drop(c))
    assert diff >= safer >= 0
    return k, safer, diff


def go():
    for s in ("s", "0", "1", "20", "21", "3"):
        p.small = s == "s"
        p.at88 = 4 if s == "s" else int(s[0])
        p.at198 = 3 if len(s) == 1 else int(s[1])
        for fn in (p.local, p.credits, p.factors):
            fn.cache_clear()
        yvals = range(3) if len(s) == 1 else ([0] if s == "20" else [1, 2])
        weights = json.load(gzip.open(src / "pair555T" / (s + ".gz")))
        total = F()
        before = [F()] * 32
        after = [F()] * 32
        w = 0
        for row, v in weights:
            if row[0] != "p":
                continue
            _, z, l, r, d, e, f, order = row
            w += v
            order[order.index(100)] = 200
            price = F(
                p.core.evaluate(p.core.request(row, (1, 0, 1, 1, 0, 0, 0), "555T"))[
                    352
                ],
                p.core.S,
            )
            regular, cor = p.credits(z, l, r, (d, e, f)) if z < 2 else (0, {})
            if z >= 3:
                for u in range(1, 32, 2):
                    before[u] += price * v
                    after[u] += price * v
                continue
            qq = [q for q in range(16) if q % (2 ** (l - 1)) == r]
            terms = {
                (q, y): tuple(
                    sum(vals, F()) / 864
                    for vals in zip(*(direct(z, q, j, s, y, d, e, f) for j in range(9)))
                )
                for q in qq
                for y in yvals
            }
            reg = min(sum(terms[q, y][0] for q in qq) for y in yvals)
            assert reg == regular, (reg, regular)
            total += v * reg
            for q in qq:
                bonus = min(terms[q, y][1] for y in yvals)
                assert bonus >= cor[q % 4]
                before[2 * q] += v * price
                after[2 * q] += v * (price - bonus)
        improvement = max(before) - max(after)
        print(
            s,
            "regular",
            total * 10**15 // w,
            "direct352",
            improvement * 10**15 // w,
            flush=True,
        )


if __name__ == "__main__":
    p.thin100()
    p.core.factors = p.factors
    go()
