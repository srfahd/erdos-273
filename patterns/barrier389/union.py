"""One simultaneous pure assignment on each of the two integer witnesses."""

from collections import Counter
import gzip
from itertools import combinations
import json
from math import gcd, lcm
from pathlib import Path
import sys

G = 6912
pair = (2916, 65536)


def sites(s):
    head = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: 10, 72: 6}
    extra = {
        96: (27, 11)[s],
        108: (23, 3)[s],
        192: (11, 27)[s],
        256: (43, 59)[s],
        768: 23,
    }

    def lift(x):
        y = (x + 1) % 144
        if y % 2 and y % 3 != 2:
            y += 64 * (1 - 2 * (y % 3))
        return y % 144

    free = {lift(x) for x in range(144) if all(x % m != r for m, r in head.items())}
    live = [
        x
        for x in range(G)
        if x % 144 in free and all(x % m != r for m, r in extra.items())
    ]
    q = 2 * (1 - s)
    for z in (0, 1, 3, 5):
        for l in range(1, 5 if z < 2 else 2):
            for u in (range(2 ** (l - 1)) if l < 4 else (q, q + 4)):

                def keep(x):
                    return 3 * (x % 2) + x % 3 == z and x // 2 % 2 ** (l - 1) == u

                yield [x for x in live if keep(x)], [x for x in range(48) if keep(x)]


def options(s, raw):
    """Preserve test compatibility, while choosing a better address inside a region."""
    res = {}
    locations = list(sites(s))
    assert len(locations) == 20 and len(raw) == 561
    for m, [(a, w)] in raw:
        assert w == 10**11
        if type(m) != int or gcd(385, m) != 1:
            continue
        d = gcd(48, m)
        h = gcd(G, m)
        cand = set(range(h))
        for V, T in locations:
            allowed = {x % d for x in T}
            hits = Counter(x % h for x in V)
            if a in allowed:
                mx = max(hits.values())
                cand &= {b for b, n in hits.items() if n == mx}
            else:
                cand = {b for b in cand if b % d not in allowed}
        assert cand
        res[m] = [v for b in sorted(cand) for v in range(b, m, h)]
    assert len(res) == 28
    return res


def choose(opts):
    """Assign the most constrained label first, retaining all allowed full lifts."""
    chosen = {}
    while opts:
        m = min(opts, key=lambda n: (len(opts[n]), n))
        chosen[m] = opts.pop(m)[0]
        for n in opts:
            if tuple(sorted((m, n))) != pair:
                d = gcd(m, n)
                opts[n] = [x for x in opts[n] if (x - chosen[m]) % d]
    return chosen


def check(side, raw, chosen):
    """Recheck the indicator vector and every price directly at the selected lift."""
    assert len(chosen) == 28
    for V, T in sites(side):
        for m, [(a, w)] in raw:
            if type(m) != int or gcd(385, m) != 1:
                continue
            b = chosen[m]
            assert 0 <= b < m
            d = gcd(m, 48)
            allowed = {x % d for x in T}
            assert (b % d in allowed) == (a in allowed)
            h = gcd(m, G)
            count = Counter(x % h for x in V)
            assert count[b % h] == (max(count.values()) if a in allowed else 0)
    overlaps = [
        (i, j)
        for i, j in combinations(sorted(chosen), 2)
        if (chosen[i] - chosen[j]) % gcd(i, j) == 0
    ]
    assert overlaps == [pair]


if __name__ == "__main__":
    path = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("points.json.gz")
    )
    data = json.load(gzip.open(path))
    for side in range(2):
        raw = data[str(side)][0]
        chosen = choose(options(side, raw))
        check(side, raw, chosen)
        print("side", side)
        print("pure residues", sorted(chosen.items()))
    print("sole intersecting pair", pair, "mass at most 1 /", lcm(*pair))
    print("PASS")
