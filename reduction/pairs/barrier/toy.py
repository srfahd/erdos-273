"""Small exact checks for the grouped lower bound. Pass the C++ source path."""

from math import gcd, isqrt, lcm
from fractions import Fraction as F
from collections import defaultdict
import subprocess as sp
from tempfile import TemporaryDirectory
import sys
from pathlib import Path

C = 10000
N = 20000
K = 14
c = Path(sys.argv[1]).read_text()
assert c.count("smoothCap = 1000000000000LL") == 1
c = c.replace("smoothCap = 1000000000000LL", f"smoothCap = {C}LL")
tmp = TemporaryDirectory()
where = Path(tmp.name)
exe = where / "mini"

(where / "mini.cpp").write_text(c)
sp.run(
    ["c++", "-std=c++17", "-O2", "-ftrapv", where / "mini.cpp", "-o", exe], check=True
)


def prime(x):
    return x > 1 and all(x % j for j in range(2, isqrt(x) + 1))


def smooth(x):
    for p in (2, 3, 5, 7):
        while x % p == 0:
            x //= p
    return x == 1


xs = [s for s in range(1, C + 1) if smooth(s)]
ds = {s: [h for h in xs if s % h == 0] for s in xs}
xden = 35 * lcm(*xs)
cs = {11: 148, 13: 149, 17: 152, 19: 147, 23: 161, 29: 159, 31: 157, 37: 160}
for q in (101, 151, 499):
    ps = [p for p in range(11, q) if prime(p)]
    rc = [1] + [0] * K
    den = 1
    for p in ps:
        a, b = (cs[p], 100) if p in cs else (20, 13)
        prob = [(b * p - a) * p**K] + [
            (p - 1) * a * p ** (K - j) for j in range(1, K + 1)
        ]
        rc = [sum(prob[i] * rc[j - i] for i in range(j + 1)) for j in range(K + 1)]
        den *= b * p ** (K + 1)
    isp = [prime(2 * q * i + 1) for i in range(N + 1)]
    groups = defaultdict(list)
    for v in range(1, N + 1):
        if gcd(v, 210) > 1:
            continue
        t = v
        k = 0
        wt = den
        for p in ps:
            if t % p == 0:
                a, b = (cs[p], 100) if p in cs else (20, 13)
                assert wt % b == 0
                wt = wt // b * a
                while t % p == 0:
                    t //= p
                    k += 1
                    assert wt % p == 0
                    wt //= p
        if t > 1 or k > K:
            continue
        i = 0
        while 32 ** (i + 1) <= v:
            i += 1
        groups[k, i, v % 3, isp[v]].append((v, wt))
    total = 0
    for (k, i, b, p), members in groups.items():
        A = sum(w for _, w in members)
        Fh = {h: sum(w for v, w in members if h * v <= N and isp[h * v]) for h in xs}
        for s in xs:
            Y = sum(Fh[h] for h in ds[s])
            if not Y:
                continue
            total += sum(
                max(0, (20 * Y << (k + r)) - 7 * (q - 1) * A)
                * rc[r]
                * (1 << (2 * K - k - r))
                for r in range(K + 1)
            ) * (xden * 4 // (35 * s))
    exact = F(total, den**2 * 13 * q * xden * (1 << (2 * K)))
    cpp = F(
        int(sp.check_output([exe, str(N), str(q), str(q)], text=True).split()[1]),
        10**17,
    )
    print(q, float(exact), float(cpp), float(exact - cpp))
    assert 0 < exact - cpp < F(1, 10**11)

tmp.cleanup()
