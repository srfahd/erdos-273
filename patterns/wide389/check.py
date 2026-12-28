"""Whole-region comparisons with a redundant modulus 36."""

import gzip
import json
import sys
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, Check, Pair, rows, g, rem, core, update
from high389 import prices

seq = (30, 42, 22, 60, 66, 70, 88)


def domain(a, b):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    U = [x for x in range(144) if all(x % m != r for m, r in head.items())]
    assert len(U) == 61

    def relabel(x):
        y = (x + 1) % 144
        if y % 2 and y % 3 != 2:
            y = (y + 64 * (1 - 2 * (y % 3))) % 144
        return y

    return rows.Domain(sorted(map(relabel, U)), 4, 2)


def transfer():
    base = domain(0, 6)
    count = 0
    for a, b in product(range(36), (6, 30)):
        if a % 6 in (3, 5) or a in (6, 30) or a % 12 == 10:
            continue
        U = domain(a, b)

        # Interchange the two second ternary digits above 0 on the
        # transformed odd parity. This preserves all binary columns.
        def exchange(x):
            if b == 6 or x % 6 != 3 or x % 9 == 0:
                return x
            return (x + (48 if x % 9 == 3 else -48)) % 144

        assert sorted(map(exchange, U)) == list(base)
        count += 1
    assert count == 38
    print("placements", count)

    target = domain(0, 3)
    count = 0
    for a, b in product(range(36), range(72)):
        if a % 6 in (3, 5) or a in (6, 30) or a % 12 == 10 or b % 6 not in (3, 5):
            continue

        def permute(x):
            if x % 2:
                return x
            # Map the deleted pair b+1 mod 72 to 4 mod 72, fixing region 2.
            u = (x + 3 - b) % 16
            d = x % 3 if b % 6 == 3 else (1, 0, 2)[x % 3]
            v = d + 3 * ((x // 3 + 1 - (b + 1) // 3) % 3)
            return u + 16 * ((v - u) * 4 % 9)

        assert sorted(map(permute, range(144))) == list(range(144))
        assert sorted(map(permute, domain(a, b))) == list(target)
        count += 1
    assert count == 456
    print("odd placements", count)
    covered = 0
    for a, b in product(range(36), range(72)):
        reduced = a % 6 in (3, 5) or a in (6, 30) or a % 12 == 10
        quarter = all(
            x % 6 not in (3, 5) and x not in (6, 30) for x in (a, b)
        ) and not (a % 12 == 10 and b % 24 == 22 and (a - b) % 9)
        extra = not reduced and (b in (6, 30) or b % 6 in (3, 5))
        assert not (quarter and extra)
        assert reduced or quarter or extra
        covered += quarter or extra
    print("including quarter comparison", covered)
    assert covered == 1500


class Wide(Replay):
    def __init__(self, b):
        U = domain(0, b)
        self.X = Check(U, g)
        if b == 6:
            assert self.X.ms == [24, 24, 0, 4, 0, 9]
            assert self.X.tags[0] == self.X.tags[1]
        else:
            assert b == 3 and self.X.ms == [24, 22, 0, 6, 0, 9]
        self.pair = {p: Pair(U, g, p) for p in (5, 7, 11)}
        self.l = sorted(self.pair[5].labels)
        self.zms = list(rem)
        self.obs = self.l + list(self.X.V) + self.zms
        self.m3 = [m % 3 == 0 if type(m) == int else bool(m[0]) for m in self.obs]
        self.code = "0"
        self.cap = None


def run(b, filename):
    ranges = ("035" if b == 6 else "0135", "0135", "03", "0135", "0135", "03", "03")
    core.K, core.E = prices.table(update, core)
    forest = json.load(gzip.open(here / filename))
    remaining = set()
    for word in product(*ranges):
        code = "".join(word)
        keys = [key for key in forest if code.startswith(key)]
        if not keys:
            remaining.add(code)
        else:
            assert len(keys) == 1
    assert not remaining
    print("remaining", sorted(remaining))
    replay = Wide(b)
    stats = []
    for path in sorted(forest):
        assert len(path) <= len(ranges) and all(c in r for c, r in zip(path, ranges))
        fixed = {10: 0, 28: 0, 40: 0, **dict(zip(seq, map(int, path)))}
        result = replay.test(forest[path], fixed)
        print(path, *result, flush=True)
        stats.append(result)
    print(
        "whole",
        len(stats),
        sum(v[0] for v in stats),
        sum(v[1] for v in stats),
        min(v[2] for v in stats),
    )


if __name__ == "__main__":
    transfer()
    run(6, "cert.json.gz")
    run(3, "odd.gz")
    print("PASS")
