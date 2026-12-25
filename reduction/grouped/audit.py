"""Small independent check of the two kinds of coefficient in crossings.cpp."""

import subprocess as sp
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod
from tempfile import TemporaryDirectory

from check import HERE, G, R, S, build

q = 101
P = [p for p in range(2, q) if all(p % i for i in range(2, isqrt(p) + 1))]
C = dict(
    zip(
        P,
        [
            F(t, 100)
            for t in (100, 100, 100, 100, 148, 149, 152, 147, 161, 159, 157, 160)
        ]
        + [F(20, 13)] * (len(P) - 12),
    )
)
W = 105
N, N2 = 128, 64


def kernel(u, p, prime):
    # Positive exponents cycle from exponent 1 modulo the squarefree W.
    t = 1
    while pow(p, t + 1, W) != p % W:
        t += 1
    result = defaultdict(F, u)
    factor = (C[p] if prime else 1) * F(p**t, p**t - 1)
    for e in range(1, t + 1):
        for r, v in u.items():
            result[r * p**e % W] += v * factor / p**e
    return result


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as work:
        from pathlib import Path

        tmp = Path(work)
        src = (HERE / "crossings.cpp").read_text()
        # Check the full CRT transform directly at several arguments.
        instrument = """  transform();
  for(int y : {0,1,2,3,5,7,11,13,17,101,303,707,10201,255254}){
    I t=0;
    for(int x=0;x<W;x++)if(gcd(1+2LL*x*y,W)>1)t+=wheel[x];
    assert(t==phase[y]);
  }
"""
        assert src.count("  transform();") == 1
        (tmp / "crt.cpp").write_text(src.replace("  transform();", instrument))
        build(tmp / "crt.cpp", tmp / "crt")
        sp.check_output([tmp / "crt", "101", "101", "128", "64"])
        assert src.count("W = 255255") == 1 and src.count("{3, 5, 7, 11, 13, 17}") == 1
        src = src.replace("W = 255255", "W = 105").replace(
            "{3, 5, 7, 11, 13, 17}", "{3, 5, 7}"
        )
        (tmp / "toy.cpp").write_text(src)
        build(tmp / "toy.cpp", tmp / "toy")
        _, n, leaves, _, *z = map(
            int, sp.check_output([tmp / "toy", "101", "101", "128", "64"]).split()
        )

    # Residue sums using exact infinite geometric series.
    u = {1: F(1)}
    for p in P[4:]:
        u = kernel(u, p, True)
    sel = {}
    raw = {}
    for g in G:
        saturated = tuple(p for p in P[:4] if R // g % p)
        if saturated not in sel:
            v = u
            for p in saturated:
                v = kernel(v, p, False)
            sel[saturated] = v
        v = sel[saturated]
        raw[g] = [
            sum(x for r, x in v.items() if gcd(1 + 2 * r * g * b, W) == 1) / g
            for b in (q, q * q, 0)
        ]

    def factor(t):
        result = {}
        for p in P:
            if t % p == 0:
                e = 0
                while t % p == 0:
                    t //= p
                    e += 1
                result[p] = e
        return result if t == 1 else None

    def tail(p, e):
        return C[p] / p**e if e else F(1)

    f = {}
    for t in range(1, N * P[-1] + 1):
        a = factor(t)
        if a is None or t > N * max(a, default=1):
            continue
        f[t] = a
    assert (len(f), sum(t > N for t in f)) == (n, leaves)
    vals = {}
    for t, a in f.items():
        h = prod((tail(p, e) for p, e in a.items()), start=F(1))
        v = 0
        for e, j in enumerate((q, 1)):
            y = 1 + 2 * t * q ** (e + 1)
            if gcd(y, W) > 1:
                continue
            if (e == 0 or t <= N2) and (
                any(y % p == 0 for p in P if p >= 19) or pow(2, y - 1, y) != 1
            ):
                raw[gcd(t, R)][e] -= h
            else:
                v += j
        vals[t] = v
    scores = {}
    for t in f:
        scores[t] = sum(
            vals[d] if d * d == t else vals[d] + vals[t // d]
            for d in range(1, isqrt(t) + 1)
            if t % d == 0
        )
    deductions = defaultdict(F)
    cap = 7 * q * q
    for t, a in f.items():
        if t > N:
            continue
        left = max(0, cap - 20 * scores[t])
        gap = F(left)
        mass = F(1)
        for p in P:
            e = a.get(p, 0)
            if p <= 7 or p < max(a, default=1) or t * p <= N:
                mass *= tail(p, e) - tail(p, e + 1)
            else:
                mass *= tail(p, e)
                if left:
                    gain = min(left, 20 * (scores[t * p] - scores[t]))
                    gap *= 1 - tail(p, e + 1) * gain / (tail(p, e) * left)
        deductions[gcd(t, R)] += mass * (cap - gap) / (13 * q * q)
    maxcost = maxcredit = 0
    for i, g in enumerate(G):
        x, y, total = raw[g]
        a = F(z[2 * i], S) - 20 * (q * x + y + total / (q - 1)) / (13 * q * q)
        b = deductions[g] - F(z[2 * i + 1], S)
        assert 0 <= a < F(1, 10**11) and 0 <= b < F(1, 10**11), (g, float(a), float(b))
        maxcost = max(maxcost, a)
        maxcredit = max(maxcredit, b)
    print("PASS CRT and", len(G), "shells", n, "nodes", leaves, "leaves")
    print(
        "maximum widths rounded up in units of 10^-18",
        -(-maxcost * S // 1),
        -(-maxcredit * S // 1),
    )


if __name__ == "__main__":
    main()
