"""Generate the 108 shells of the twelve-row calculation. Standard library only."""

from collections import defaultdict
from math import gcd, lcm

Q = 5040
B = 1058400
core = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 28, 42, 70, 72, 112, 126)
a = (0, 1, 1, 9, 2, 5, 15, 11, 14, 27, 26, 18, 10, 65, 78, 53)
base = [
    (180, 123),
    (210, 192),
    (240, 22),
    (280, 230),
    (336, 330),
    (420, 318),
    (630, 503),
    (1008, 954),
]
anchors = [(96, 10, 16, 2), (108, 17, 9, 3), (100, 19, 5, 5), (196, 14, 7, 7)]
classes = list(zip(core, a)) + base
for m, r, b, p in anchors:
    hits = [j for j in range(r, m, gcd(m, Q)) if j // b % p == 0]
    assert len(hits) == 1
    classes.append((m, hits[0]))
assert lcm(*(m for m, r in classes)) == B and len(dict(classes)) == 28


def survive():
    live = bytearray([1]) * B
    for m, r in classes:
        live[r::m] = bytes(B // m)
    # Hold the two low binary digits and one ternary digit fixed.
    for p, r, b in [
        (2, 4, 32),
        (2, 8, 32),
        (3, 3, 27),
        (5, 1, 25),
        (7, 1, 49),
        (2, 16, 32),
        (3, 9, 27),
        (5, 5, 25),
        (7, 7, 49),
    ]:
        shift = (B // b) * pow(B // b, -1, b) * r % B
        shifts = [shift * j % B for j in range(p)]
        for x in range(B):
            if x // r % p:
                continue
            ids = [(x + t) % B for t in shifts]
            k = sum(live[t] for t in ids)
            for i, t in enumerate(ids):
                live[t] = int(i < k)
    return live


def main():
    rows = defaultdict(lambda: [0] * 12)
    den = defaultdict(int)
    for x, y in enumerate(survive()):
        g = gcd(x // 4, 8) * gcd(x // 3, 9) * gcd(x, 25 * 49)
        rows[g][x % 12] += y
        den[g] += 1
    assert len(rows) == 108
    for g in sorted(rows):
        print(g, den[g], *rows[g])


if __name__ == "__main__":
    main()
