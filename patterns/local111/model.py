"""Local grid realizations for orientation 111 after requiring 1 in A."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from math import comb, gcd, isqrt

if not __debug__:
    raise RuntimeError("Enable assertions")

# Binary eighth, ternary address, residue at 5 or 25, residue at 7.
# Only the relevant parts of the binary and ternary addresses are used.
locations = {
    10:   (0, 0, 0, None),
    28:   (0, 0, None, 0),
    30:   (0, 0, 1, None),
    40:   (1, 0, 3, None),
    42:   (0, 1, None, 1),
    60:   (1, 0, 2, None),
    70:   (0, 0, 4, 2),
    100:  (1, 0, 4, None),
    126:  (0, 1, None, 4),
    150:  (0, 0, 9, None),
    210:  (0, 1, 4, 3),
    240:  (1, 1, 1, None),
    280:  (2, 0, 4, 6),
    400:  (1, 0, 19, None),
    420:  (1, 1, 4, 5),
    600:  (1, 0, 14, None),
    1200: (5, 0, 24, None),
}
points = {}
for m, (_, _, a, b) in locations.items():
    assert all((m + 1) % d for d in range(2, isqrt(m + 1) + 1))
    d, f = gcd(m, 25), gcd(m, 7)
    assert m == gcd(m, 16) * gcd(m, 9) * d * f
    assert (a is None) == (d == 1) and (b is None) == (f == 1)
    points[m] = {(x, y) for x, y in product(range(25), range(7))
                 if (a is None or x % d == a) and (b is None or y % f == b)}
    assert len(points[m]) * d * f == 175


# Addresses at 16, 3 and 25 specify residues modulo 1200 after normalization.
residues = {(n//2 % 8, n % 3, n % 25): n for n in range(1200)
            if n % 2 == 0 and n % 3 in (0, 1)}
assert len(residues) == 400
reserve = {240, 400, 600, 1200}


@cache
def reassignment(E):
    def traces(m):
        return [{x for x in E if x % m == a} for a in range(m)]
    assert 4 <= len(E) <= 10
    masks = {m: traces(m) for m in reserve}
    minima = tuple(min(len(E - A - B) for A in masks[d] for B in masks[400])
                   for d in (240, 600))
    assert min(minima) >= 2
    return len(E), *minima


def active(z, e, j):
    return tuple(m for m, (u, v, _, _) in locations.items()
                 if 2 * (e-u) % gcd(m, 16) == 0 and (z+3*j-v) % gcd(m, 9) == 0)


@cache
def evaluate(z, labels, missing):
    # The omission changes V only. All positions are still counted in the test.
    skip = (150, 210)[z] if missing else None
    V = set.union(*(points[m] for m in labels if m != skip))
    private = {m: len((points[m] & V).difference(*(points[n] for n in labels if n != m)))
               for m in labels}
    assert all(bool(size) == (m != skip) for m, size in private.items())
    if z == 0 and 40 in labels:
        assert sum(private[m] for m in (10, 30, 40, 60, 100, 150)) >= 18
        assert private[600] >= 1

    counts = Counter(gcd(m, 175) for m in labels)
    assert set(counts) <= {5, 7, 25, 35}
    r, t, l, k = (counts[i] for i in (5, 7, 25, 35))
    lifts = l - int(z == 0)
    threshold = k + int(z == 0)
    # Deleting more positions cannot increase the projected cell count.
    assert 0 <= r <= 5 and 0 <= t <= 7 and 0 <= lifts <= 25
    minimum, trials = 36, 0
    for rows in combinations(range(5), r):
        for cols in combinations(range(7), t):
            left = [(x, y) for x, y in V if x % 5 not in rows and y not in cols]
            for L in combinations(range(25), lifts):
                n = len({(x % 5, y) for x, y in left if x not in L})
                minimum = min(minimum, n)
                trials += 1
    assert trials == comb(5, r) * comb(7, t) * comb(25, lifts)
    left = V.difference(*(points[m] for m in labels if m not in reserve))
    return minimum, threshold, {m for m in labels if private[m]}, {x for x, _ in left}


def swap(word):
    return "".join(sorted(word.translate(str.maketrans("02", "20"))))


def main():
    masks = ["".join(s) for i in range(5) for s in combinations("0123", i)]
    pairs = [(a, b) for a, b in product(masks, repeat=2)
             if len(a) >= 3 and len(b) >= 2 and max(len(a), len(b)) == 4 and "1" in a]
    reps = {min((a, b), (swap(a), swap(b))) for a, b in pairs}
    assert len(pairs) == 14 and len(reps) == 10
    results, projections = {}, set()
    for pair in pairs:
        observed, private, E = [set(), set()], set(), set()
        for z, e, j in product(range(2), range(8), range(3)):
            q = e % 4
            missing = str(q) not in pair[z]
            n, threshold, live, exposed = evaluate(z, active(z, e, j), missing)
            E.update(residues[e, z, x] for x in exposed)
            if n >= threshold:
                observed[z].add(str(q))
            private.update(live)
            key = z, q, missing
            assert results.setdefault(key, (n, threshold)) == (n, threshold)
        assert all(observed[z] == set(pair[z]) for z in range(2))
        assert private == set(locations)
        projections.add(frozenset(E))
    assert len(projections) == 1
    E, = projections
    print("pairs", len(pairs), "representatives", len(reps), "private labels per model", len(locations))
    print(" ".join(a + "/" + b for a, b in sorted(reps)))
    print("region quarter omitted minimum threshold")
    for key in sorted(results):
        print(*key, *results[key])
    print("exposed residues after normalization", sorted(E))
    print("size and reassignment minima for 240 and 600", *reassignment(E))
    print("PASS")


if __name__ == "__main__":
    main()
