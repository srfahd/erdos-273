"""Integer replay of projected assignments for the (17,9) representative.

Run on the unmodified note-25 directory extracted from the Pérez archive.
The 96-cell bounds and the assignment inequalities are external inputs.
"""

import argparse
from functools import lru_cache
import gzip
import json
from itertools import product
import math
import os
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("note25", type=Path)
parser.add_argument("--tree", choices=("both", "odd22", "odd28"))
parser.add_argument(
    "--fast",
    action="store_true",
    help="Use Pérez's integer accelerator compiled as build/paired.so",
)
parser.add_argument(
    "--first", type=int, default=0, help="Start of a diagnostic subrange"
)
parser.add_argument("--last", type=int, help="Exclusive end of a diagnostic subrange")
args = parser.parse_args()
here = Path(__file__).resolve().parent
src = args.note25.resolve()
os.chdir(src)
sys.path.insert(0, str(src))
import direct_support as ds
import joint_compact as jc
import low
import rows
import savings

if args.fast:
    from joint_fast import FastCheck as Check, FastPair as Pair
else:
    from joint_exact import JointCheck as Check, Pair
from rows import F, SCALE as S, CELLS as T, MASS as mass

W, G = savings.extension()
W = rows.BANK + W[:19]
G = list(map(int, Path("high/credits.txt").read_text().split())) + G[:19]
for name in ["fixed22", "more23", "more24", "more25", "more25b"]:
    W += rows.read_bank(name + ".txt")
    G += [10 * int(x) for x in Path(name + "-gains.txt").read_text().split()[1:]]
for name, n, q in [("jdirect71x", 1, 83), ("jdirect71z", 1, 83), ("set71even", 8, 73)]:
    W += list(map(ds.Direct, rows.read_bank(name + ".txt")))
    G += [v // 10**8 * 10**8 for v in savings.raw(name + ".log", n, q)]
for name in json.loads(Path("lines/jobs.json").read_text())["labels"]:
    w, x = ds.bound(Path("lines") / (name + ".row.txt"))
    W.append(w)
    G.append(x)
assert len(G) == len(W) == 160


def readK(fn):
    (s, _, _, _, E), *t = [
        list(map(int, l.split())) for l in Path(fn).read_text().splitlines()
    ]
    assert s == S and [tuple(l[:5]) for l in t] == T
    return [a - b for *_, a, b in t], E


K0, E0 = readK("early/early.txt")
assert E0 == 0
K1, E = readK("outerx/high.txt")
K = [a + b for a, b in zip(K0, K1)]
assert (
    sum(K0) == 829189206450314 and sum(K1) + E == 273177504861697 and E == 281437906704
)
rem = low.remainders()
g = rows.enumerate_labels()
for m in (36, 72):
    del g[0][0][m]


def free(a72=9):
    return [
        x
        for x in range(144)
        if all(
            x % m != r
            for m, r in zip((4, 6, 12, 16, 18, 36, 72), (0, 1, 3, 3, 5, 17, a72))
        )
    ]


Z = (0, 1, 2, 3, 5)
B = 10**14


def up(f):
    return -((-f.numerator * B) // f.denominator)


def upper(f):
    return -((-f.numerator * S) // f.denominator)


pos = [i for i, t in enumerate(T) if t[1]]
neg = [i for i, t in enumerate(T) if not t[1]]
basic = [i - 8 * t[1] for i, t in enumerate(T)]
rate = [(6, 2, 1)[t[1]] for t in T]
freq = [int(55440 * m) for m in mass]
assert all(F(f, 55440) == m for f, m in zip(freq, mass))


def integer(v):
    return isinstance(v, int) and v >= 0


def readtree(tag, X):
    r, l, orders, params, t = jc.read(tag)
    assert tuple(r) == (0, 1, 3, 3, 5, 17, 71)
    assert tag in ("odd22", "odd28", "both")
    fixed = (
        {10: 0, 22: 3}
        if tag == "odd22"
        else {10: 0, 22: 0, 28: 3 if tag == "odd28" else 0}
    )

    def go(t, f):
        if isinstance(t[0], list):
            yield f
        else:
            m = t[0]
            assert m in X.labels and m not in f
            specific = {z for j, z in f.items() if not j % 3}

            def orbit(s, j):
                z = s * 3 + max(j, 0)
                return z if j < 0 or z in specific else (s, X.tags[z])

            children = [(s, j) for s, j, w in t[1:]]
            assert set(children) <= set(X.rooms[m])
            assert {orbit(s, j) for s, j in children} == {
                orbit(s, j) for s, j in X.rooms[m]
            }
            for s, j, b in t[1:]:
                yield from go(b, {**f, m: 3 * s + max(0, j)})

    return l, orders, params, list(go(t, fixed))


@lru_cache(None)
def coupon(h):
    shape = isinstance(W[h], ds.Direct)
    wc = [[int(w * B) for w in line] for line in W[h]]
    assert all(
        F(w, B) == x for line, target in zip(wc, W[h]) for w, x in zip(line, target)
    )
    mu = [max(x) for x in zip(*wc)]
    sup = [6 * x for x in mu]
    if isinstance(W[h], ds.Bound):
        sup = [0] * 96
    elif shape:
        for i in pos:
            c = max(sum(wc[z][i] for z in R) for R in ((0, 1, 2), (3, 4, 5)))
            sup[basic[i]] += rate[i] * (c - mu[i])
    return shape, wc, mu, sup


PURE = (96, 108, 192)
SPLITS = ((96, 3), (192, 3), (108, 5))
PERIOD = math.lcm(144, *PURE)
assert PERIOD == 1728


def region(t):
    return 3 * (t % 2) + (t % 3)


@lru_cache(None)
def maximum_unions():
    """For each region and each subset of PURE, compute the exact joint price."""
    positions = set(free())
    reachable = [k for k in range(PERIOD) if k % 144 in positions]
    result = {}
    for z in Z:

        def masks(m):
            return [
                sum(1 << x for x in reachable if x % m == t)
                for t in range(m)
                if region(t) == z
            ]

        choices = [masks(m) for m in PURE]
        for flags in product((False, True), repeat=3):
            sets = [options if flag else [0] for flag, options in zip(flags, choices)]
            result[z, flags] = max(
                (x | y | w).bit_count() for x, y, w in product(*sets)
            )
    assert all(
        result[z, flags] == result[0, flags]
        for z in (1, 2)
        for flags in product((False, True), repeat=3)
    )
    return result


def joint_price(weights, fixed):
    counts = maximum_unions()
    options = [(fixed[m],) if m in fixed else Z for m in PURE]
    value = max(
        sum(weights[z] * counts[z, tuple(x == z for x in target)] for z in Z)
        for target in product(*options)
    )
    return (S * value + PERIOD - 1) // PERIOD


@lru_cache(None)
def geometries():
    """Check all actual placements giving maximum coverage at each split."""
    U = set(free())
    family = [rows.Domain([x for x in range(PERIOD) if x % 144 in U], 6, 3)]
    result = {"": (free(), None)}
    for depth, (m, z) in enumerate(SPLITS):
        next_family = []
        values = set()
        for domain in family:
            counts = {t: 0 for t in range(m) if region(t) == z}
            for x in domain:
                if region(x) == z:
                    counts[x % m] += 1
            top, second = sorted(set(counts.values()), reverse=True)[:2]
            values.add((top, second))
            for t, count in counts.items():
                if count == top:
                    next_family.append(
                        rows.Domain([x for x in domain if x % m != t], 6, 3)
                    )
        assert len(values) == 1
        top, second = values.pop()
        assert (top, second, len(next_family)) == [
            (18, 12, 4),
            (9, 6, 24),
            (16, 12, 72),
        ][depth]

        # Same sorted profile and all the same pure prices in this family.
        signatures = {
            (rows.profiles(domain, 6, 3), tuple(rows.third(domain, r) for r in g[0][0]))
            for domain in next_family
        }
        assert len(signatures) == 1
        result["1" * depth + "0"] = (family[0], (m, z, second))
        result["1" * (depth + 1)] = (next_family[0], None)
        family = next_family
    return result


class Verify:
    def __init__(self, tag, code):
        self.X = Check(free(), g)
        self.l, self.o, self.y, self.f = readtree(tag, self.X)
        self.code = code
        domain, self.cap = geometries()[code]
        if code:
            self.X = Check(domain, g)
        self.pair = {p: Pair(self.X.U, g, p) for p in (5, 7, 11)}
        assert self.l == sorted(self.pair[5].labels)
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]

    @lru_cache(None)
    def q(self, h):
        z, i, j, k, p, t, o = self.y[h]
        return self.make(z, i, j, k, p, t, tuple(self.o[o]))

    @lru_cache(1024)
    def make(self, z, i, j, k, p, t, order):
        assert (
            z in Z
            and all(type(x) == int for x in (z, i, j, k, p, t))
            and 0 <= i <= 800
            and 0 <= 7 * j <= 6000
            and 0 <= 11 * k <= 10000
            and p in self.pair
            and t in (0, 1)
        )
        assert all(integer(y) for y in order) and sorted(order) == list(
            range(len(self.l))
        )
        v = self.pair[p].prices(z, {5: i, 7: j, 11: k}, t, [self.l[x] for x in order])
        val = [v[m] for m in self.l] + [w[z] for w in self.X.V.values()]
        for m in self.zms:
            val.append(
                upper(
                    rem[m]
                    * math.prod(
                        F(1000, 1000 - r)
                        for q, r in zip((5, 7, 11), (i, j, k))
                        if m[1] % q == 0
                    )
                )
            )
        w = [up(f) for f in rows.tailweights(self.X.f[z], i, j, k)]
        assert all(w[i] == 0 for i in neg)
        return z, val, w

    def check(self, f, cert):
        L, V, C = cert
        # Price integers in units 1/S. The weights on all cells have denominator 6B.
        lp = [[0] * len(self.obs) for _ in range(6)]
        y = [[0] * 96 for _ in range(6)]
        c = [[0] * 96 for _ in range(2)]
        b = 0
        s = 0
        weights = [0] * 6
        for h, weight in L:
            assert integer(weight) and (integer(h) or (type(h) == list and len(h) == 7))
            z, val, w = self.q(h) if type(h) is int else self.make(*h[:6], tuple(h[6]))
            weights[z] += weight
            b += self.X.ms[z] * weight
            s += weight
            for i, x in enumerate(val):
                lp[z][i] += x * weight
            for i in pos:
                y[z][i] += 6 * w[i] * weight
                c[z // 3][basic[i]] += rate[i] * w[i] * weight
        assert s > 0
        total = b * S // self.X.mod
        if not self.code:
            total -= joint_price(weights, f)
            omit = set(PURE)
        else:
            omit = set()
            for decision, (m, z) in zip(self.code, SPLITS):
                if decision == "1":
                    assert f.get(m, z) == z
                    omit.add(m)
            if self.cap:
                m, z, n = self.cap
                lp[z][self.obs.index(m)] = (n * S * weights[z] + PERIOD - 1) // PERIOD
        for i, m in enumerate(self.obs):
            if m in omit:
                continue
            opt = [f[m]] if m in f else (Z if self.m3[i] else (0, 3))
            if self.m3[i]:
                total -= max(lp[z][i] for z in opt)
            else:
                total -= max(sum(lp[z + j][i] for j in range(3)) for z in opt)
        for z, d, t in V:
            assert z in Z and integer(d) and integer(t)
            for i, sign in self.X.forms[d]:
                x = -((-sign * t * 55440 * B) // freq[i])
                if T[i][1]:
                    y[z][i] += 6 * x
                c[z // 3][basic[i]] += rate[i] * x
        extra = [0] * 96
        for h, u, a in C:
            assert integer(a) and integer(h) and sorted(u) == list(range(6))
            shape, w, m, sup = coupon(h)
            if shape:
                assert min(u[:3]) >= 3 or max(u[:3]) < 3
            total += a * G[h]
            for i in range(96):
                extra[i] += a * sup[i]
            for i in pos:
                for s0, z in enumerate(u):
                    if z == 4:
                        continue
                    x = a * w[s0][i]
                    y[z][i] -= 6 * x
                    if shape:
                        c[z // 3][basic[i]] -= rate[i] * x
                if not shape:
                    for line in c:
                        line[basic[i]] -= rate[i] * a * m[i]
        for i in pos:
            rho = max(row[i] for row in y)  # Includes unused zero.
            extra[i] += rho
            for line in c:
                line[basic[i]] -= rho * rate[i] // 6
        for i in neg:
            extra[i] += max(0, c[0][i], c[1][i])
        margin = total * 6 * B - sum(a * b for a, b in zip(extra, K)) - max(extra) * E
        return F(margin, 6 * B * S * s)


def run():
    print("Pérez input tables", sum(K0), sum(K1), E, len(W))
    margins = []
    count = 0
    leaves = 0
    for tag, n in (("odd22", 386), ("odd28", 280), ("both", 506)):
        if args.tree and args.tree != tag:
            continue
        tests = {"": Verify(tag, "")}
        test = tests[""]
        assert test.X.ms == [12, 12, 12, 10, 0, 10] and len(test.f) == n
        with gzip.open(here / (tag + ".json.gz"), "rt") as data:
            cert = json.load(data)
        assert len(cert) == n
        assert len(set(test.X.tags[:3])) == 1 and test.X.tags[3] != test.X.tags[5]
        assert all(m in test.X.V for m in PURE)
        lo = args.first
        hi = args.last if args.last is not None else n
        assert 0 <= lo < hi <= n
        start = len(margins)
        for i in range(lo, hi):
            entry = cert[i]
            assert set(entry) in (
                {""},
                {"0", "1"},
                {"0", "10", "11"},
                {"0", "10", "110", "111"},
            )
            for code, proof in entry.items():
                if code not in tests:
                    tests[code] = Verify(tag, code)
                margin = tests[code].check(test.f[i], proof)
                assert margin > 0, (tag, i, code, margin)
                margins.append(margin)
                count += len(proof[0])
        leaves += hi - lo
        print(
            tag,
            "range",
            lo,
            hi,
            "excluded leaves",
            hi - lo,
            "certificates",
            len(margins) - start,
            "minimum at scale 10^15",
            int(min(margins[start:]) * 10**15),
            flush=True,
        )
    print("Total leaves", leaves, "certificates", len(margins), "weighted tests", count)
    print(
        "Smallest normalized margin, floored at scale 10^15", int(min(margins) * 10**15)
    )
    print("PASS" if leaves == 1172 else "PASS subrange")


if __name__ == "__main__":
    run()
