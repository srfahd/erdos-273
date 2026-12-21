"""One fixed core placement for the weighted barrier."""

from fractions import Fraction
from math import gcd, lcm, isqrt

core = (4, 6, 10, 12, 16, 18, 30, 36, 40, 60, 28, 42, 70, 72, 112, 126)
residues = (0, 1, 0, 9, 2, 5, 5, 27, 6, 2, 2, 23, 28, 3, 106, 29)
Q = lcm(*core)


def allowed(m):
    t = m
    for p in (2, 3, 5, 7):
        while t % p == 0:
            t //= p
    return t == 1 and m >= 4 and all((m + 1) % k for k in range(2, isqrt(m + 1) + 1))


assert Q == 5040 and all(map(allowed, core))
survive = [all(j % m != r for m, r in zip(core, residues)) for j in range(Q)]
score = Fraction(Q - sum(survive), Q)
for m in range(4, 1000001, 2):
    if m not in core and allowed(m):
        score += Fraction(1, m)
        if m <= 10000:
            g = gcd(m, Q)
            score -= Fraction(
                min(survive[j::g].count(False) for j in range(g)), lcm(Q, m)
            )
if score <= Fraction(911, 1000):
    raise ArithmeticError("base")
for p, r in [(2, 2), (2, 4), (2, 8), (3, 3), (3, 1), (5, 1), (7, 1), (2, 1)]:
    b = {2: 16, 3: 9, 5: 5, 7: 7}[p]
    h = next(i for i in range(Q) if i % b == r and i % (Q // b) == 0)
    for i in range(Q):
        if i // r % p == 0:
            fibre = [(i + j * h) % Q for j in range(p)]
            n = sum(survive[k] for k in fibre)
            for j, k in enumerate(fibre):
                survive[k] = j < n
counts = {}
for d in range(2, Q + 1, 2):
    if Q % d == 0:
        shell = [s for i, s in enumerate(survive) if gcd(i, Q) == d]
        counts[d] = 1000000 * sum(shell) // len(shell)
print(
    "int sh[5040]={" + ",".join(str(counts.get(gcd(j, Q), 0)) for j in range(Q)) + "};"
)
