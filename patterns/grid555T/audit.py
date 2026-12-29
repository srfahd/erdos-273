"""Audit hypotheses, actual incidences and the three transcripts."""

import gzip
import json
from collections import Counter
from math import gcd
from check import here, d, variants

if not __debug__:
    raise RuntimeError("Enable assertions")


def incidence(word, thirds, fixed):
    A = {m: r for m, r, *_ in json.loads((d.here / (word + ".json")).read_text())}
    s = int(word[3])
    print(word, int(thirds), "fixed", len(fixed), "largest", max(fixed))
    by_address = {}
    for m in sorted(fixed):
        assert A[m] % 2
        x = next(x for x in range(72) if (x - A[m]) % gcd(m, 72) == 0)
        if m % 3:
            location = "both"
        else:
            location = {5: "R0", 3: "R1"}[x % 6]
        quarters = [q for q in range(4) if (2 * q - 2 - x + A[40]) % gcd(m, 8) == 0]
        ys = (
            [y for y in range(3) if (3 * y - x + A[126]) % gcd(m, 9) == 0]
            if location == "R1" and thirds
            else list(range(3))
        )
        key = location, "".join(map(str, quarters)), "".join(map(str, ys))
        by_address.setdefault(key, []).append(m)
    for k in sorted(by_address):
        print(*k, *by_address[k])
    with gzip.open(d.here / (word + ".gz")) as stream:
        return Counter(k[0] for k, v in json.load(stream))


def run():
    lines = []
    for mode in ("fast", "signed", "direct"):
        data = (here / (mode + ".txt")).read_text().splitlines()
        assert len(data) == 5 and data[-1] == "PASS"
        lines.append([row.split() for row in data[1:4]])
    for idx, args in enumerate(variants):
        counts = incidence(*args)
        word, thirds, fixed = args
        left, right, summed = (rows[idx] for rows in lines)
        assert (
            left[:6]
            == right[:6]
            == [
                word,
                str(int(thirds)),
                str(len(fixed)),
                str(max(fixed)),
                str(counts["p"]),
                str(16 if thirds else 8),
            ]
        )
        assert summed[:2] == left[:2]
        for row in (left, right):
            assert sum(map(int, row[-3:-1])) == int(row[-1]) > 0
        assert int(summed[2]) - int(summed[3]) == int(summed[-1]) > 0
        assert abs(int(left[-1]) - int(right[-1])) <= 8
        assert abs(int(summed[-1]) - int(right[-1])) <= 1
    print("PASS")


if __name__ == "__main__":
    run()
