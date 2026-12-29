"""Check every rank-one price change against an integer grid of pair breakpoints."""

import check
import gzip, json
from collections import Counter
import sys
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Enable assertions")
assert sys.argv[3:] in (["--fast"], ["--signed"])
m = check.core
check.n.physical = check.prev.physical
m.factors = lambda *args: check.prev.terms(*args)[:3]
code = (1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1, 1)
a = Counter()
records = Counter()
worst = Q()
with gzip.open(check.here / "GT-A.gz") as stream:
    cert = json.load(stream)
for k, x in cert:
    if k[0] != "p":
        continue
    req, used = check.key(k, code, "555T")
    if not used:
        continue
    a[k[1], k[2], k[3], k[4]] += 1
    shape, (d, e, f), order, H = req
    hist = check.sieve.histogram(shape, check.sieve.A, check.sieve.J)
    # Use integer coordinates with one denominator for each axis.
    px = 7**6 * (1000 - e)
    py = 11**5 * (1000 - f)
    vs = lambda i: 1000 * 7 ** (6 - i)
    wt = lambda j: 1000 * 11 ** (5 - j)
    grid = [
        (s, t)
        for s in (0, px, vs(1), vs(2), vs(3))
        for t in (0, py, wt(1), wt(2), wt(3))
    ]
    contrib = {}
    for _, _, c, i, j in m.mixed.values():
        if c > 1 or i + j == 0:
            continue
        assert not i * j or max(i, j) <= 3
        contrib[i, j] = tuple(
            min(s, vs(i)) * min(t, wt(j)) if i * j else (vs(i) * t if i else wt(j) * s)
            for s, t in grid
        )
    # Initial cap deficits.
    base = tuple((-e * 7**6 * t - f * 11**5 * s) for s, t in grid)
    amounts = Counter()
    for (aa, bb), (count, _) in hist.items():
        if count == 0:
            continue
        top = 0
        for mod in order:
            i, j, c, r, s = m.mixed[mod]
            if r + s:
                break
            if i <= aa and j <= bb:
                top += 1000 // (5**c)
        assert top >= d
        if used == 1 and aa != 1:
            continue
        # The old and new vectors contain the pair loss at every breakpoint.
        old = base
        new = base
        v = w = 0
        for mod in order:
            i, j, c, r, s = m.mixed[mod]
            if i > aa or j > bb or c > 1 or not (r + s):
                continue
            increments = contrib[r, s]
            old = tuple(map(int.__add__, old, increments))
            nv = max(old)
            if mod not in (70, 210):
                new = tuple(map(int.__add__, new, increments))
            nw = max(new)
            assert nv - v >= nw - w
            amounts[mod] += count * ((nv - v) - (nw - w))
            v, w = nv, nw
    # The rounding check concerns the change to the original mixed prices.
    gross = m.task(req)
    adjusted = check.prices((req, used))
    scale = px * py * (2**check.sieve.A * 3**check.sieve.J) * (1000 - d)
    for mod in gross:
        diff = gross[mod] - adjusted[mod]
        h = amounts[mod] * m.S * 40 - diff * scale
        assert h >= 0, (mod, h, diff)
        worst = max(worst, Q(h, scale))
        records[bool(diff)] += 1
print(
    "refined", sum(a.values()), "fees", sum(records.values()), "changed", records[True]
)
print("largest excess in price units", worst)
assert worst <= 2
print("PASS")
