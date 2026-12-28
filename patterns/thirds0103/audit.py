"""Exhaust physical addresses and check the two overlap bounds before weighting."""

from collections import Counter
import gzip
from itertools import product
import json

from check import here, manifest


def normalize(a, b, c):
    order = list(dict.fromkeys((b, a, c, 0, 1, 2)))
    return tuple(map(order.index, range(3)))


def roles(a, b, c, r, s):
    p = normalize(a, b, c)
    # First make the third of 180 zero. Relabel simultaneously for 378 and 396.
    u = 3 if r == 9 else p[r % 3]
    v = 6 if s == 6 else 3 * (s // 3) + p[s % 3]
    return p[a], p[c], u, v


def fits(code, shape, i, j, x, y, a, b, arm, pos):
    r, s, t, u, p, q = code
    if (p, q) != (i, j) or (shape and shape != (a, b)):
        return False
    if r != 8 and r != x or s != 8 and s != y:
        return False
    if t != 8 and t != arm:
        return False
    if u == 11:
        return pos != 0
    return u in (9, 10) or u == pos


def check_cover(data):
    used = Counter()
    for a, b, c, r, s in product(range(3), range(3), range(3), range(10), range(7)):
        i, j, x, y = roles(a, b, c, r, s)
        for arm, q, bit96, bit192, bit256 in product(
            (1, 3), range(9), range(2), range(2), range(2)
        ):
            alpha = 16 - bit256
            beta = alpha - 8 * bit96 - 4 * bit192
            # 8 means the small parity. Odd eighth 5 may be taken to 1.
            u = (0 if q % 2 == 0 else (1 if q == 5 else q)) if q < 8 else 8
            codes = {
                name
                for name, (code, shape) in data.items()
                if fits(code, shape, i, j, x, y, alpha, beta, arm, u)
            }
            assert codes - {"fast12"}
            assert any(not name.startswith(("outside", "joint-")) for name in codes)
            used.update(codes)
    assert set(used) == set(data)
    print("placements", 27 * 10 * 7 * 2 * 9 * 8, "minimum hits", min(used.values()))


def check_saving():
    # 10 and 30 have distinct digits, fixed to 0 and 1. 60 uses another,
    # normalized to 2. A fine label costs only when inside a full cylinder.
    n = 0
    for m40, m240, m270, m100, m150, m250 in product(range(5), repeat=6):

        def credit(q, zero):
            digits = [0, 1, 2]
            if q in (1, 5):
                digits.append(m40)
            if q == 3:
                digits.append(m240)
            if zero:
                digits.append(m270)
            fine = sum(w for m, w in ((m100, 40), (m150, 40), (m250, 8)) if m in digits)
            overlap = 200 * (len(digits) - len(set(digits))) + fine
            return min(overlap, max(0, 200 * len(digits) + 88 - 800))

        row = {q: credit(q, True) + 8 * credit(q, False) for q in (1, 3, 5, 7)}
        assert all(row[q] >= 88 for q in (1, 3, 5))
        # This gives the weighted minimum for arbitrary nonnegative multipliers.
        assert 88 * min(row[1] - 88, row[5] - 88) + 112 * row[7] >= 88 * 112
        n += 1
    print("digit assignments", n)


if __name__ == "__main__":
    data = manifest()
    check_cover(data)
    check_saving()
    rows = (here / "replay.txt").read_text().splitlines()
    assert rows[-1] == "PASS"
    reported = {name: (int(n), int(v)) for name, n, v in map(str.split, rows[1:-1])}
    assert set(reported) == set(data)
    counts = Counter()
    details = Counter()
    for name in data:
        cert = json.load(gzip.open(here / (name + ".gz")))
        assert (
            reported[name][0] == sum(k[0] == "p" for k, m in cert)
            and reported[name][1] > 0
        )
        counts.update(k[0] for k, m in cert)
        for k, m in cert:
            if k[0] == "p" and len(k) == 9:
                details[k[4]] += 1
    assert set(details) == set(range(7))
    print("files", len(data), "records", sorted(counts.items()))
    print("subset tests", sorted(details.items()))
    name = min(data, key=lambda name: reported[name][1])
    print("minimum", name, reported[name][1])
    print("PASS")
