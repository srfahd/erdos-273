"""Audit mixed, high and pure bands after actual list deletions."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
import gzip, json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
from check import files, core as check
from join210.audit import lengths, mean
from functools import cache


@cache
def entry(counts, caps, z, forbidden):
    g, h, k = (Q(1000, 1000 - c) for c in caps)

    def surviving(length, gamma, p):
        return min(Q(1), max(gamma / p, gamma * (1 - length)))

    a, b, c = counts
    A = surviving(a, g, 5)
    C = surviving(c, k, 11)
    B = surviving(b, h, 7)
    restricted = surviving(b + Q(1 + z, 7), h, 7)
    outside = min(A, max(1, 4 - forbidden) * g / 5)
    assert g / 5 <= outside <= A
    delta = B - restricted

    def rank(bit, width, gamma, p):
        return gamma if bit else (width - gamma / p) * p / (p - 1)

    def coeff(i, j, t):
        x = rank(i, A, g, 5) * rank(j, restricted, h, 7)
        if not j:
            x += rank(i, outside, g, 5) * delta * 7 / 6
        return x * rank(t, C, k, 11)

    vals = {bits: coeff(*bits) for bits in product(range(2), repeat=3)}
    vals[None] = (A * restricted + outside * delta) * C
    assert min(vals.values()) >= 0
    return vals


def avg(rows):
    return sum(k * v for k, v in Counter(rows).items()) / len(rows)


def audit(z, l, u, key, caps, n, align112=False):
    high, pure = Counter(), Counter()
    mixed = check.bands(z, l, u, key, caps[0], n=n)
    s, h, p, j = map(int, key)
    quarters = [q for q in range(4) if q % (2 ** (l - 1)) == u]
    # Expand all nine possible positions, even inside the same third of 126.
    triples = {
        tuple(
            sorted(
                tuple(lengths(z, q, y, s, h, p, j, X) for q in quarters)
                for y in range(9)
            )
        )
        for X in range(9 if z == j else 1)
    }
    assert len(triples) == 1 + (z == j == 1)
    for rows in triples:
        # Sort the 81 excesses, retaining only the n smallest.
        excess = sorted(
            sum(max(Q(), a - 1) for a, _, _ in row) for row in rows for _ in range(9)
        )
        expected = 88 * (n - 72) if z == 0 and key == "1110" and 1 in quarters else 0
        assert sum(excess[:n]) == Q(expected, 1000)

        def discount(a):
            cap = Q(4, 5)
            return max(Q(), Q(1000 * min(a, cap) - caps[0], 1000 - caps[0]))

        for t in range(l, 5):
            width = 2 ** (4 - t)
            bands = [
                mean(
                    sorted(discount(a) for a, _, _ in row for _ in range(2))[
                        width // 2 : width
                    ]
                )
                for row in rows
            ]
            remaining = sorted(bands * 9)[:n]
            assert mixed[0][t - 1] == remaining[0]
            assert mixed[1][t - 1] == avg(remaining[27:])

        def banned(q):
            labels = [10]
            if z == 0:
                labels.append(30)
            if q == s:
                labels.append(40)
            if z == 0 and h == 0 and q % 2 == 0:
                labels.append(60)
            return len(labels)

        tagged = [
            [
                entry(
                    (a, b + Q(align112 and q == 0 and lift == 0, 7), c),
                    caps,
                    z,
                    banned(q),
                )
                for q, (a, b, c) in zip(quarters, row)
                for lift in range(2)
            ]
            for row in rows
        ]
        for bits in tagged[0][0]:
            data = [sorted([r[bits] for r in row], reverse=True) for row in tagged]
            for t in range(1 if bits is None else l, 5):
                width = 2 ** (4 - max(t, l))
                start = 0 if bits is None else width // 2
                bands = [mean(row[start:width]) for row in data]
                remaining = sorted(bands * 9)[81 - n :]
                if bits is None:
                    pure[t, False] = max(pure[t, False], remaining[-1])
                    pure[t, True] = max(pure[t, True], avg(remaining))
                else:
                    high[t, bits, False] = max(high[t, bits, False], remaining[-1])
                    high[t, bits, True] = max(high[t, bits, True], avg(remaining[:-27]))
    assert check.weights(
        z, l, u, key, caps, n, keep70=True, boost=True, align112=align112
    ) == (high, pure)


def run():
    jobs = set()
    paths = files(sys.argv[1])
    assert paths
    tests = special = 0
    for path in paths:
        cut, key = path.stem.split("-")
        for k, _ in json.load(gzip.open(path)):
            if k[0] != "p":
                continue
            req, flag = check.request(cut, k, key)
            tests += 1
            special += flag
            z, l, u = k[1:4]
            if z < 2:
                jobs.add((z, l, u, key[:4], req[1], len(req[0][0])))
    print("files", len(paths), "tests", tests, "special", special, flush=True)
    print("sets of widths", len(jobs), flush=True)
    for job in sorted(jobs):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
