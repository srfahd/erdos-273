"""Recheck the rank-transport witnesses without importing the search code."""

from ast import literal_eval
import csv
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
from pathlib import Path
import sys
import re

if not __debug__:
    raise RuntimeError("Enable assertions")
files = list(map(Path, sys.argv[1:]))
cases = {
    int(row["once"]): row for row in csv.DictReader(files[0].read_text().splitlines())
}
targets = [
    tuple(map(int, line.split()[1:])) for line in files[1].read_text().splitlines()
]
assert len(set(targets)) == len(targets) == 176


def domains(target):
    need, k, a, b = target
    row = cases[k]
    shift = 1 - int(row["a6"])
    f = {m: (int(row["a" + str(m)]) + shift) % m for m in (4, 6, 10, 12, 16, 18)}
    parity = f.pop(10) % 2
    f[36], f[72] = a, b
    bset = [
        (x, y)
        for x, y in product(range(16), range(9))
        if all(
            x % gcd(m, 16) != u % gcd(m, 16) or y % gcd(m, 9) != u % gcd(m, 9)
            for m, u in f.items()
        )
    ]
    assert sum(4 if x % 2 == parity else 5 for x, y in bset) == need
    per = [set() for _ in range(6)]
    for x, y in bset:
        v = next(r for r in range(x, 144, 16) if r % 9 == y)
        per[3 * ((x - parity) % 2) + y % 3].add(v)
    return parity, per


def width(points):
    sizes = sorted(Counter(x % 9 for x in points).values(), reverse=True)
    return tuple(sizes) + (0,) * (3 - len(sizes))


def tops():
    grid = list(product((1, 2, 3, 4), (1, 2)))
    for bits in product((False, True), repeat=len(grid)):
        s = {p for bit, p in zip(bits, grid) if bit}
        if all((u, v) in s for x, y in s for u, v in grid if u >= x and v >= y):
            yield s


up = list(tops())
assert len(up) == 15


@cache
def inequalities(w):
    # Binary bands are indexed by the number of powers of two up to index 4 reached from the left.
    tiles = [
        (4 - x.bit_length(), 2 - int(y != 0)) for y, n in enumerate(w) for x in range(n)
    ]
    return [sum(t in s for t in tiles) for s in up]


@cache
def dom(a, b):
    return sum(a) <= sum(b) and all(
        t * sum(b) >= u * sum(a) for t, u in zip(inequalities(a), inequalities(b))
    )


@cache
def relaxed(a, b):
    return any(
        dom(a, tuple(sorted(w, reverse=True)))
        for w in product(*(range(n + 1) for n in b))
    )


@cache
def match(A, B):
    reachable = {0}
    for a in A:
        reachable = {
            v | (1 << j)
            for v in reachable
            for j, b in enumerate(B)
            if not (v >> j & 1) and relaxed(a, b)
        }
    return 7 in reachable


@cache
def gcds():
    # Sieve primes up to one more than the cutoff, then strip out factors of 2 and 3.
    flags = bytearray([1]) * 1000002
    for p in range(2, 1001):
        if flags[p]:
            flags[p * p :: p] = bytes(len(flags[p * p :: p]))
    result = set()
    for m in range(4, 1000001, 2):
        if not flags[m + 1] or m in (4, 6, 12, 16, 18, 36, 72):
            continue
        n = m
        for p in (2, 3):
            while n % p == 0:
                n //= p
        if n == 1:
            result.add(gcd(m, 144))
    return sorted(result)


def peak(s, d):
    return max(Counter(v % d for v in s).values(), default=0)


assert gcds() == [16, 18, 36, 48, 72, 144]
profile = [domains(t) for t in targets]
widths = [tuple(width(p) for p in slice_) for _, slice_ in profile]
seen = set()
panel = set()
for line in files[2].read_text().splitlines():
    if " via " not in line:
        continue
    M = re.fullmatch(r"(\d+) (\(.*\)) via (\d+) (\(.*\)) (\d{6}) ([0-9a-f]{36})", line)
    i, j = int(M[1]), int(M[3])
    assert i not in seen and min(i, j) >= 0 and max(i, j) < 176
    seen.add(i)
    panel.add(j)
    assert literal_eval(M[2]) == targets[i] and literal_eval(M[4]) == targets[j]
    assert profile[i][0] == profile[j][0]
    perm = list(map(int, M[5]))
    assert sorted(perm[:3]) == [0, 1, 2] and sorted(perm[3:]) == [3, 4, 5]
    chosen = {x for x in range(144) if int(M[6], 16) >> x & 1}
    assert chosen <= set.union(*profile[i][1])
    for src, dst in enumerate(perm):
        P = profile[j][1][src]
        U = profile[i][1][dst] & chosen
        assert len(P) == len(U) and dom(width(P), width(U))
        assert all(peak(U, d) <= peak(P, d) for d in gcds())
assert len(panel) == 79 and len(seen) == 176
print("Witnesses", len(seen), "templates", len(panel), "no parity changes")
counts = Counter(
    sum(all(match(W[s : s + 3], widths[j][s : s + 3]) for s in (0, 3)) for j in panel)
    for W in widths
)
assert max(counts) == 1
print("Challenges served under relaxation", sorted(counts.items()))
print("PASS")
