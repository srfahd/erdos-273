"""Directed envelope and inverse sampling for the 101..200000 row test."""

from bisect import bisect_right
from fractions import Fraction as F
from itertools import product, accumulate
from math import gcd, prod, isqrt
from pathlib import Path
import sys

S = 10**36
MAX = 200000
R = 35
small = (2, 3, 5, 7)
caps = (34, 22, 15, 12)
wts = (10000, 0, 8700, 9784, 9570, 8708)
cs = (148, 149, 152, 147, 161, 159, 157, 160)


def ceil(a, b):
    return -(-a // b)


def primes():
    sieve = bytearray([1]) * (MAX + 1)
    for i in range(2, isqrt(MAX) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes((MAX - i * i) // i + 1)
    return [p for p in range(11, MAX + 1) if sieve[p]]


def small_table(prices):
    row = {}
    for line in Path(prices).read_text().splitlines():
        g, d, *v = map(int, line.split())
        a = [i * j for i, j in zip(v, wts)]
        b = max(a)
        row[g] = (b, max(sum(a[::2]), sum(a[1::2])) - b, 10000 * d)
    assert len(row) == 135
    data = []
    den = prod(p ** (k + 1) for p, k in zip(small, caps))
    retained = 0
    for t in product(*(range(k + 1) for k in caps)):
        x = prod(p**e for e, p in zip(t, small))
        u = prod(p - 1 for p in small) * (den // (x * 210))
        b, a, d = row[gcd(x, 176400)]
        for kind, num in enumerate([b, a]):
            n = (t[0] + 1) * (t[2] + 1) * (t[3] + 1) * (1 if kind else t[1] + 2)
            if not kind:
                retained += u * n
            if num:
                data.append((n, kind, t, ceil(num * u * S, d * den)))
    data.sort(reverse=True)
    total = F(2) * F(5, 2) * F(5, 4) * F(7, 6)
    return data, total - F(retained, den)


class Table:
    def __init__(self, prices):
        data, loss = small_table(prices)
        self.items = data
        self.n = [-z[0] for z in data]
        self.w = list(accumulate((z[-1] for z in data), initial=0))
        self.v = list(accumulate((z[0] * z[-1] for z in data), initial=0))
        self.pr = primes()
        self.H = [[S] + [0] * R]
        self.cost = []
        self.index = []
        zero = m2 = m4 = S
        error = 0
        total = F(2) * F(5, 2) * F(5, 4) * F(7, 6)
        for i, p in enumerate(self.pr):
            if p >= 101:
                error += ceil(
                    10
                    * (
                        ceil(loss.numerator * m2, loss.denominator)
                        + ceil(total.numerator * m4, total.denominator * 2 ** (R + 1))
                    ),
                    13 * (p - 1),
                )
                for r, y in enumerate(self.H[-1]):
                    if y == 0:
                        continue
                    a = 20 << r
                    b = 7 * (p - 1)
                    j = bisect_right(self.n, -(b // a + 1))
                    raw = a * self.v[j] - b * self.w[j]
                    if raw:
                        mass = ceil(zero * y * raw, 13 * (p - 1) * S * S)
                        self.cost.append(mass)
                        self.index.append((i, r, j, raw))
            u, d = (cs[i], 100) if i < len(cs) else (20, 13)
            zero = ceil(zero * (p * d - u), p * d)
            m2 += ceil(m2 * u, d * (p - 2))
            m4 += ceil(3 * m4 * u, d * (p - 4))
            # r(t) = u(p-1)/((dp-u)p^t) for t>=1.
            h = self.H[-1]
            new = h.copy()
            partial = 0
            for r in range(1, R + 1):
                partial = ceil(partial + h[r - 1], p)
                new[r] += ceil(partial * u * (p - 1), d * p - u)
            self.H.append(new)
        self.cdf = list(accumulate(self.cost))
        self.bound = self.cdf[-1]
        self.error = error
        print(
            "primes",
            len(self.pr) - self.pr.index(101),
            "blocks",
            len(self.cost),
            "envelope",
            self.bound,
            "omitted",
            error,
            "scale",
            S,
            file=sys.stderr,
            flush=True,
        )
        assert error * 10**6 < S and self.bound * 100 < 82 * S

    def draw(self, tape):
        k = tape.pick(self.cdf)
        i, r, j, raw = self.index[k]
        q = self.pr[i]
        a = 20 << r
        b = 7 * (q - 1)
        z = tape.below(raw)
        lo = 0
        hi = j
        while hi - lo > 1:
            t = (lo + hi) // 2
            if a * self.v[t] - b * self.w[t] <= z:
                lo = t
            else:
                hi = t
        tape.restrict(
            raw,
            a * self.v[lo] - b * self.w[lo],
            a * self.v[lo + 1] - b * self.w[lo + 1],
        )
        n, kind, x, _ = self.items[lo]
        cap = n << r
        y = []
        while r > 0:
            z = tape.below(self.H[i][r])
            lo = 0
            hi = i
            while hi - lo > 1:
                t = (lo + hi) // 2
                if self.H[t][r] <= z:
                    lo = t
                else:
                    hi = t
            tape.restrict(self.H[i][r], self.H[lo][r], self.H[lo + 1][r])
            p = self.pr[lo]
            vals = list(
                accumulate(self.H[lo][r - t] * p ** (r - t) for t in range(1, r + 1))
            )
            t = 1 + tape.pick(vals)
            y.append((p, t))
            i = lo
            r -= t
        return q, kind, cap, x, y


class Boundary(Exception):
    pass


class Interval:
    """Track a single half-open dyadic cell through conditional CDFs."""

    def __init__(self, data):
        self.base = int.from_bytes(data, "little")
        self.size = 1
        self.den = 1 << (8 * len(data))

    def below(self, m):
        return self.base * m // self.den

    def restrict(self, m, l, r):
        assert 0 <= l < r <= m
        self.base = self.base * m - l * self.den
        self.size *= m
        self.den *= r - l
        assert self.base >= 0
        if self.base + self.size > self.den:
            raise Boundary()

    def pick(self, cdf):
        k = bisect_right(cdf, self.below(cdf[-1]))
        self.restrict(cdf[-1], 0 if k == 0 else cdf[k - 1], cdf[k])
        return k


def state(table, data, target):
    tape = Interval(data)
    q, kind, cap, x, y = table.draw(tape)
    factors = [(2, x[0]), (3, 0 if kind else x[1] + 1), (5, x[2]), (7, x[3])] + y
    n = prod(e + 1 for p, e in factors)
    start = 0
    if n > target:
        start = tape.below(n)
        tape.restrict(n, start, start + 1)
    return (q, cap, n, start, target, *(h for pair in factors for h in pair))


def emit(table, source, count, target, width, stream):
    boundary = 0
    with open(source, "rb") as f:
        for i in range(count):
            data = f.read(width)
            assert len(data) == width
            try:
                print(*state(table, data, target), file=stream)
            except Boundary:
                boundary += 1
                print("?", file=stream)
        assert f.read(1) == b""
    print("boundary", boundary, flush=True)


COUNT = 131072
WIDTH = 32
TARGET = 384
UNIT = 10**12
LIMIT = F(11835, 10**6)
LEVEL = 128


def evaluate(table, scorepath, batches=1):
    null = (LIMIT * S - table.error) / table.bound
    threshold = int(null * UNIT)
    assert 0 < threshold < UNIT
    wealth = 10**90
    total = 0
    count = 0
    with open(scorepath) as results:
        for line in results:
            q, y = map(int, line.split())
            assert (q == 0 or 101 <= q <= MAX) and 0 <= y <= UNIT
            count += 1
            total += y
            wealth = wealth * (UNIT + threshold - y) // UNIT
    assert count == COUNT * batches
    point = F(table.error, S) + F(total * table.bound, count * UNIT * S)
    print("trials", count, "total", total, "unit", UNIT)
    print("sample estimate including remainder", float(point))
    print("null threshold rounded down", threshold, "/", UNIT)
    print("test product rounded down", wealth, "/", 10**90)
    print("reject at 2^-128" if wealth >= 10**90 * (1 << LEVEL) else "inconclusive")
    print("Statistical evidence for a single placement only.")


def main(evaluator=evaluate):
    import os
    from tempfile import TemporaryDirectory
    import subprocess

    here = Path(__file__).resolve().parent
    mode, *sources = sys.argv[1:]
    if len(sources) not in (1, 2):
        raise ValueError("one or two tapes required")
    if mode == "new":
        with open(sources[-1], "xb") as f:
            f.write(os.urandom(COUNT * WIDTH))
    elif mode != "replay":
        raise ValueError("expected new or replay")
    if not __debug__:
        raise RuntimeError("run without -O")
    table = Table(here / "prices.txt")
    with TemporaryDirectory() as work:
        path = Path(work)
        binary = path / "score"
        flags = []
        if sys.platform == "darwin":
            home = Path("/opt/homebrew")
            if (home / "include/gmpxx.h").exists():
                flags = ["-isystem", str(home / "include"), "-L" + str(home / "lib")]
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                "-ftrapv",
                *flags,
                str(here / "score.cpp"),
                "-lgmpxx",
                "-lgmp",
                "-o",
                str(binary),
            ],
            check=True,
        )
        with open(path / "states", "w") as stream:
            for src, target in zip(sources, [TARGET, 1536]):
                emit(table, src, COUNT, target, WIDTH, stream)
        with open(path / "states") as inp, open(path / "scores", "w") as out:
            subprocess.run([binary], stdin=inp, stdout=out, check=True)
        evaluator(table, path / "scores", len(sources))


if __name__ == "__main__":
    main()
