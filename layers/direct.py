"""Independent checks for the tails and selected shell costs with a common denominator."""

from math import comb, isqrt
from fractions import Fraction as F
from collections import Counter

from layers import check as certificate
from tempfile import TemporaryDirectory
from pathlib import Path
import os
import subprocess as sp

M = 40000000
U = 10**16


def a(p):
    for v, t in [
        (11, 157),
        (13, 162),
        (17, 170),
        (19, 174),
        (23, 191),
        (29, 193),
        (31, 194),
        (41, 212),
        (53, 240),
        (71, 255),
        (101, 275),
        (M, 285),
    ]:
        if p <= v:
            return t


def b(p):
    return {11: 158, 13: 164, 17: 157, 19: 152, 23: 166, 29: 193}.get(p, 100)


s = bytearray([1]) * (M + 2)
s[0:2] = b"\0\0"
for i in range(2, isqrt(M + 1) + 1):
    if s[i]:
        s[i * i :: i] = bytes((M + 1 - i * i) // i + 1)
print(sum(s))
T = {
    int(x[0]): list(map(int, x[1:])) for x in [x.split() for x in open("layers/table")]
}
pr = [x for x in range(11, 6501) if s[x]]
assert set(T) == set(pr[6:])
for q in pr[6:]:
    e = 1
    active = 0
    while 2 * q**e <= M:
        n = sum(s[2 * q**e + 1 :: 2 * q**e])
        if n * a(q) > (a(q) - 100) * (q - 1):
            active = e
        e += 1
    assert bool(active) == bool(T[q][1:]), (q, active)
print("sieve ok", flush=True)
poly = [1] + [0] * 19
den = totalnum = 1
margin = []
for p in pr:
    if p > max(q for q in T if T[q][1:]):
        break
    if p in T and T[p][1:]:
        n = U * 35 * a(p) * (totalnum - sum(poly))
        d = 1600 * (p - 1) * den
        assert n <= T[p][0] * d, (p,)
        margin.append(T[p][0] - n / d)
    fac = 10000 * p**20 * (p - 1)
    totalnum *= fac + p**19 * a(p) * (100 * (p - 1) + b(p))
    den *= fac
    tails = [fac, 100 * a(p) * p**19 * (p - 1)] + [
        a(p) * b(p) * p ** (20 - j) * (p - 1) for j in range(2, 21)
    ]
    u = [(j + 1) * (tails[j] - tails[j + 1]) for j in range(20)]
    poly = [sum(poly[k] * u[j - k] for k in range(j + 1)) for j in range(20)]
print("exact tails", len(margin), min(margin), max(margin))


def check(q):
    pp = [p for p in pr if p < q]
    vals = {}
    dd = 1
    for p in pp:
        d = 10000 * p**20
        dd *= d
        tails = [d, 100 * a(p) * p**19] + [
            a(p) * b(p) * p ** (20 - j) for j in range(2, 21)
        ]
        vals[p] = [x - y for x, y in zip(tails, tails[1:])]
    nom = {}
    ycut = 10**8

    def walk(k, y, r, wt):
        if k == len(pp):
            nom[y] = (r, wt)
            return
        for i, m in enumerate(vals[pp[k]]):
            if y > ycut:
                break
            walk(k + 1, y, r + i, wt * m)
            y *= pp[k]

    walk(0, 1, 0, 1)
    coeff = {}
    sub = {}
    omega = {}
    for v in nom:
        if v > M // (2 * q):
            continue
        pol = [1]
        omega[v] = 0
        for p in pp:
            j = 0
            while not v % (p ** (j + 1)):
                j += 1
            if j:
                omega[v] += 1
            pol = [
                sum(pol[k] * vals[p][i - k] for k in range(min(len(pol), i - j + 1)))
                for i in range(20)
            ]
        coeff[v] = pol
        sub[v] = [0] * 20
    divisors = {y: [v for v in coeff if y % v == 0] for y in nom}
    for y, (r, wt) in nom.items():
        for v in divisors[y]:
            sub[v][r] += wt
    table = dict(zip(T[q][1::2], T[q][2::2]))
    for ss in [1, 2, 3, 4, 6, 12]:
        smalls = [h for h in range(1, ss + 1) if ss % h == 0]
        c = a(q)
        L = (q - 1) * (c - 100)
        qe = q
        fees = F()
        while qe * 2 <= M:
            B = {
                v: sum(s[2 * h * v * qe + 1] for h in smalls if 2 * h * v * qe <= M)
                for v in coeff
            }
            ex = sum(
                wt * max(0, c * sum(B[v] for v in divisors[y]) - L)
                for y, (r, wt) in nom.items()
            )
            cost = F(ex)
            for r in range(20):
                count = Counter()
                for v in B:
                    if omega[v] > r:
                        continue
                    for b0 in range(B[v]):
                        count[(omega[v], b0)] += coeff[v][r] - sub[v][r]
                caps = sorted(
                    ((F(x, comb(r, j)), comb(r, j)) for (j, b0), x in count.items()),
                    reverse=True,
                )
                budget = L
                for unit, quantity in caps:
                    cost += unit * max(0, c * quantity - budget)
                    budget = max(0, budget - c * quantity)
            fees += cost / (100 * qe)
            qe *= q
        expect = fees * F(4 * U, 35 * ss * dd)
        assert expect <= table[2 * ss]
        print("shell", q, 2 * ss, "surplus", float(table[2 * ss] - expect), flush=True)
    for prime_factor, m0, gs in [(2, 8, 16), (3, 9, 18), (5, 5, 10), (7, 7, 14)]:
        c = a(q)
        L = (q - 1) * (c - 100)
        qe = q
        fees = F()
        while qe * 2 <= M:
            cap = M // (2 * qe)
            if c * cap <= L:
                break
            ss = m0
            while ss <= cap:
                smalls = [prime_factor**k for k in range(25) if prime_factor**k <= ss]
                B = {
                    v: sum(s[2 * h * v * qe + 1] for h in smalls if 2 * h * v * qe <= M)
                    for v in coeff
                }
                ex = sum(
                    wt * max(0, c * sum(B[v] for v in divisors[y]) - L)
                    for y, (r, wt) in nom.items()
                )
                cost = F(ex if ss <= 30000 else 0)
                for r in range(20):
                    count = Counter()
                    for v in B:
                        if omega[v] > r:
                            continue
                        for b0 in range(B[v]):
                            count[(omega[v], b0)] += coeff[v][r] - (
                                sub[v][r] if ss <= 30000 else 0
                            )
                    caps = sorted(
                        (
                            (F(x, comb(r, j)), comb(r, j))
                            for (j, b0), x in count.items()
                        ),
                        reverse=True,
                    )
                    budget = L
                    for unit, quantity in caps:
                        cost += unit * max(0, c * quantity - budget)
                        budget = max(0, budget - c * quantity)
                fees += (
                    cost
                    * F(4 * U, 35 * ss * dd * 100 * qe)
                    * (
                        F(prime_factor, prime_factor - 1)
                        if ss * prime_factor > cap
                        else 1
                    )
                )
                ss *= prime_factor
            qe *= q
        assert fees <= table[gs]
        print("saturated", q, gs, "surplus", float(table[gs] - fees), flush=True)


for q in (31, 43, 59):
    check(q)

# Independent sieve of every admissible m that could contribute a surcharge.
theta = F(70, 10**8)
for p, z in [
    (11, 158),
    (13, 164),
    (17, 170),
    (19, 174),
    (23, 191),
    (29, 193),
    (31, 194),
    (37, 212),
    (43, 240),
    (59, 255),
    (73, 275),
    (103, 285),
]:
    assert z**4 <= 95**4 * p
assert F(285, 100) ** 3 < theta * M
assert F(95, 100) ** 16 < 2 * theta**4 * 100000000**3
with TemporaryDirectory() as work:
    exe = Path(work) / "sieve"
    sp.run(
        [
            os.environ.get("CXX", "c++"),
            "-std=c++17",
            "-O3",
            "-ftrapv",
            Path(__file__).with_name("sieve.cpp"),
            "-o",
            exe,
        ],
        check=True,
    )
    items = {}
    charges = {}
    for line in sp.check_output([exe], text=True).splitlines():
        m, y, d, p = map(int, line.split())
        assert m not in charges
        w = F(y, d * m)
        if p >= 31:
            charges[m] = w
        if w > theta:
            assert p >= 31
            items[m] = w - theta
    assert items == certificate.surcharges()
    print("all surcharges agree", len(items))
    # Witness against extending the same unweighted charge budget without changes.
    assert len(charges) >= 1564
    witness = sum(sorted(charges.values(), reverse=True)[:1564])
    err, fees = certificate.read()
    needed = F(1145011610086, 10**12) + sum(fees.values()) + err + witness
    assert needed > 1 + certificate.TARGET
    print("1564 candidate charges", float(witness), "raw floor", float(needed))
