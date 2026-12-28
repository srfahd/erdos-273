"""Audit mixed, high and pure bands after actual list deletions."""

from collections import Counter
from fractions import Fraction as Q
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
mode = sys.argv[1]
assert mode in ("distinct", "shared", "trimdistinct", "trimshared")
distinct = mode.endswith("distinct")
module = "digit210" if distinct else "join210"
sys.path[:0] = [str(here.parent / module), str(here.parent)]
from audit import check, lengths, entry, mean


def avg(rows):
    return sum(k * v for k, v in Counter(rows).items()) / len(rows)


def audit(z, l, u, key, caps, n):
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
            cap = Q(4 - int(z == 1 and distinct), 5)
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

        tagged = [[entry(x, caps, z) for x in row] for row in rows]
        for bits in tagged[0][0]:
            data = [sorted([r[bits] for r in row] * 2, reverse=True) for row in tagged]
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
    assert check.weights(z, l, u, key, caps, n) == (high, pure)


def run():
    jobs = set()
    files = sorted((here / mode).glob("*.gz"))
    assert files
    tests = special = 0
    for path in files:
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
    print("files", len(files), "tests", tests, "special", special, flush=True)
    print("sets of widths", len(jobs), flush=True)
    for job in sorted(jobs):
        audit(*job)
    print("PASS")


if __name__ == "__main__":
    run()
