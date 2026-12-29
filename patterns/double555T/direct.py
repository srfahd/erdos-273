"""Enumerate the complete physical period and the independent addresses."""

from fractions import Fraction as F
from collections import defaultdict
from functools import cache
from pathlib import Path
from math import gcd
import sys, gzip, json

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from double555T import check as d
from pair555T import check as p
from more198Z import check as core

P = 64 * 27


def point(z, q, j, s, y, caps):
    a = F(1, 5) + F(1, 125)
    if z == 0:
        a += F(1, 5)
    if q % 2:
        a += F(1, 25)
    if not q % 2 and z == 0:
        a += F(1, 25) + F(j == 0, 5)
    if q % 4 == 1:
        a += F(1, 5)
    if z == 0 and q % 2:
        a += F(1, 5)
    b = (
        int(not q % 2)
        + int(z == 1) * (1 + int(not (j % 3)))
        + int(s != "s" and q % 8 == 0)
    )
    c = 1 + int(z == 1) * (1 + int(j % 3 == y)) + int(s != "s" and str(q % 4) == s[0])
    return value(a, b, c, z, *(F(v, 1000) for v in caps))


@cache
def value(a, b, c, z, h, e, f):
    U = lambda j: max(0, F(j, 7) - e) / (1 - e)
    V = lambda j: max(0, F(j, 11) - f) / (1 - f)
    full = max(F(1, 5) / (1 - h), min(1, (1 - a) / (1 - h)))
    width = F(1, 5) / (1 - h)
    slack = max(0, h - a)
    t0 = max(F(1, 25), F(1, 5) - slack) / (1 - h)
    t1 = max(F(1, 25), F(1, 5) - max(0, slack - F(4, 25))) / (1 - h) if z else 0
    assert 0 <= t0 <= width <= full and 0 <= t1 <= width

    def integral(b, c):
        # Integrate the comparison on the initial intervals.
        B = C = last = F()
        for t in sorted([t0, t1, z * width, full]):
            B += (t - last) * U(b + int(t <= t0) + int(t <= t1))
            C += (t - last) * V(c + int(t <= z * width))
            last = t
        return B * V(c) + C * U(b) - full * U(b) * V(c), B, C

    base, B, C = integral(b, c)
    add7 = C * (U(b + 1) - U(b))
    add11 = B * (V(c + 1) - V(c))
    more11 = integral(b, c + 1)[0] - base
    assert more11 >= add11
    return base, add7, add11, more11, (add7 if b <= 3 else F())


@cache
def cells(z, l, u):
    return tuple(
        x for x in range(P) if x // 2 % 2 ** (l - 1) == u and x % 3 + 3 * (x % 2) == z
    )


@cache
def locations(z, l, u, g):
    r = defaultdict(list)
    for x in cells(z, l, u):
        r[x % g].append(x)
    return r


@cache
def table(z, l, u, s, caps):
    choices = range(3) if len(s) == 1 else (int(s[1]),)
    if z >= 3:
        return 0, {}
    terms = [
        {x: point(z, x // 2, x // 3 % 9, s, y, caps) for x in cells(z, l, u)}
        for y in choices
    ]
    base = min(sum(v[0] for v in t.values()) for t in terms) / P
    extras = {}
    for m in (336, 352, 396, 448, 378):
        g = gcd(m, P)
        k = {336: 1, 352: 2, 396: 3 if s == "21" else 2, 448: 1, 378: 4}[m]
        for r, xx in locations(z, l, u, g).items():
            extras[m, r] = min(sum(t[x][k] for x in xx) for t in terms) / P
    return base, extras


def go():
    p.lengths = d.lengths
    core.factors = p.factors
    print("case credit 336 352 396 448 378")
    for s in ("s", "00", "01", "1", "20", "21", "3"):
        p.small = s == "s"
        p.at88 = 4 if s == "s" else int(s[0])
        p.at198 = 3 if len(s) == 1 else int(s[1])
        p.include112 = True
        for f in (p.local, p.factors, p.credits):
            f.cache_clear()
        cert = json.load(gzip.open(root / "double555T" / (s + ".gz")))
        total = F()
        w = 0
        labels = (336, 352, 396, 448, 378)
        old = {m: [F()] * gcd(P, m) for m in labels}
        new = {m: x.copy() for m, x in old.items()}

        for k, v in cert:
            if k[0] != "p":
                continue
            w += v
            _, z, l, u, *end = k
            caps = tuple(end[:3])
            fees = core.evaluate(core.request(k, (1, 0, 1, 1, 0, 0, 0), "555T"))
            base, bonus = table(z, l, u, s, caps)
            if z < 2:
                assert base == p.credits(z, l, u, caps)[0]
            total += v * base
            for m in labels:
                price = F(fees[m], core.S)
                for r in locations(z, l, u, gcd(P, m)):
                    old[m][r] += v * price
                    lower = bonus.get((m, r), 0) if m != 378 or s == "21" else 0
                    new[m][r] += v * (price - lower)

        unit = F(10**15, w)
        print(
            s,
            int(total * unit),
            *[int((max(old[m]) - max(new[m])) * unit) for m in labels],
            flush=True
        )


if __name__ == "__main__":
    go()
