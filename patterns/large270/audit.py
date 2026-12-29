"""Audit the quarter choices, residue projection and factor selection at 420."""

from collections import Counter
import gzip
import json
from math import gcd
import check

if not __debug__:
    raise RuntimeError("Enable assertions")
code = check.code
for m in (10, 22, 28, 30, 40, 42, 60, 66, 70, 88, 100, 126, 150, 210, 250, 270, 420):
    def eligible(x):
        if m in (10, 22, 70, 88, 250):
            return x % 2 == 0
        if m == 28:
            return x % 4 == 0
        if m in (30, 150):
            return x % 6 == 0
        if m == 40:
            return x % 8 == 2
        if m in (42, 66, 126, 210):
            return x % 6 == 4
        if m == 60:
            return x % 12 == 10
        if m == 100:
            return x % 4 == 2
        if m == 270:
            return x % 2 == 1
        assert m == 420
        return x % 6 == 0 and x % 4 == 0

    g = gcd(144, m)
    assert {x % g for x in range(144) if eligible(x)} == {
        r for r in range(g) if check.allowed(m, r, code, None, "555T")
    }

with gzip.open(check.here / "S.gz") as stream:
    cert = json.load(stream)
counts = Counter(k[0] for k, v in cert)
rows = Counter()
for k, v in cert:
    if k[0] == "p":
        _, z, level, r, d, e, f, order = k
        rows[z, level] += 1
        if z <= 1:
            Q = check.Q
            for q in check.n.columns(level, r):
                for j in range(9):
                    caps = d, e, f
                    L = 208 + 240*(z == 0) + (40 + 200*z)*(q % 2) + 200*(q % 4 == 1)
                    b = (q % 2 == 0) + z + (z == 1 and j % 3 == 0)
                    H = Q(max(0, L - d), 1000 - d)
                    U = Q(max(0, 1000*b - 7*e), 7*(1000-e))
                    V = Q(max(0, 1000*(1+z) - 11*f), 11*(1000-f))
                    n = 2 if z or q % 2 == 0 else 1
                    extra = Q(max(0, 1000*(b+n) - 7*e), 7*(1000-e)) - U
                    outside = 4 - 1 - int(not z or q % 2) - int(q % 4 == 1)
                    J = max(Q(), 1-H-Q(200*outside, 1000-d)) * extra
                    assert (H,U,V,J,Q()) == check.physical(z, q, j, caps, code[7:])
print("records", sorted(counts.items()))
print("tests", sorted(rows.items()))
for mode in ("fast", "signed"):
    k, t, j, m = (check.here / (mode + ".txt")).read_text().split()
    assert k == "tests" and j == "margin" and int(t) == counts["p"] and int(m) > 0
    print(mode, m)
print("PASS")
