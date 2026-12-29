"""Ordinary periods and a few binary addresses. No fixed digits above 3."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import gzip
import json
import math
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from pair555T import check as p
from more198Z import check as core

assert core.mixed[100] == (2, 0, 2, 0, 0) and 200 not in core.mixed
assert core.mixed[150] == (1, 1, 2, 0, 0)
assert core.mixed[270] == (1, 3, 1, 0, 0)
code = (1, 0, 1, 1, 0, 0, 0)
at112 = 0 if "--transfer" in sys.argv else 3


def lengths(z, q, j):
    w = (
        208
        + 240 * (z == 0)
        + 40 * (q % 2 == 1)
        + 200 * (q % 4 == 1)
        + 200 * (z == s and q % 2 == 1)
        + 200 * (z == 0 and j == 0)
    )
    g = (q % 2 == 0) + (z == 1) + (z == 1 and j % 3 == 0) + (q == at112)
    h = 1 + (z == 1) + (q % 4 == at88)
    return w, g, h


def allowed(m, r, *args):
    z = r % 3 + 3 * (r % 2)
    q = r // 2
    if m in (10, 22, 28, 40, 70, 88, 100, 112, 250) and r % 2:
        return False
    if m == 28:
        return q % 2 == 0
    if m == 40:
        return q % 4 == 1
    if m == 60:
        return z == s and q % 2 == 1
    if m == 88:
        return q % 4 == at88
    if m == 100:
        return q % 2 == 1
    if m == 112:
        return q % 8 == at112
    if m in (30, 150, 270):
        return z == 0
    if m in (42, 66, 126, 198, 210, 330):
        return z == 1
    if not s and m == 336:
        return r % 2 == 0 and q % 4 == 1
    if (not s and m == 448) or (s and m == 352):
        return r % 2 == 0 and q % 4 == 1
    return True


labels = {336: 2, 396: 1, 448: 2}


@cache
def extra(z, l, u, caps, m, r):
    n = math.gcd(64 * 27, m)
    denom = math.lcm(3, 2**l, n)
    qs = [q for q in p.columns(l, u) if (2 * q - r) % math.gcd(16, m) == 0]
    rows = [j for j in range(9) if (3 * j + z - r) % math.gcd(27, m) == 0]
    assert qs and rows
    return min(
        sum(p.local(z, q, j, y, caps)[labels[m]] for j in rows for q in qs)
        / (denom * len(rows) * len(qs))
        for y in (0, 1)
    )


def solve(word, B):
    global s, at88
    s = int(word[3])
    at88 = 0 if s else 3
    # The width function already includes 112. Turn off
    # the additional eighth-0 term of the earlier mixed comparison.
    p.small = True
    p.at198 = 3
    p.include112 = False
    p.lengths = lengths
    core.allowed, core.factors = allowed, p.factors
    for fun in (p.local, p.credits, p.factors, extra):
        fun.cache_clear()
    with gzip.open(here / (word + ".gz")) as stream:
        cert = json.load(stream)
    keys = {core.request(k, code, "555T") for k, v in cert if k[0] == "p"}
    assert all(strip == 0 for _, strip, _ in keys)
    jobs = {k: core.evaluate(k) for k in sorted(keys)}
    n, old = core.check(code, "555T", None, cert, B, jobs)
    weight = 0
    pair = overlap = Q()
    before = {
        m: Counter({r: Q() for r in range(math.gcd(144, m)) if allowed(m, r)})
        for m in labels
    }
    after = {m: F.copy() for m, F in before.items()}
    for k, v in cert:
        if k[0] != "p":
            continue
        weight += v
        _, z, l, u, d, e, f, order = k
        caps = d, e, f
        if z < 2:
            pair += v * p.credits(z, l, u, caps)[0]
        if s == 0 and z == 0 and 1 % (2 ** (l - 1)) == u:
            assert lengths(0, 1, 0)[0] == 1088
            overlap += Q(88 * v, 216 * (1000 - d))
        fees = jobs[core.request(k, code, "555T")]
        for m in labels:
            fee = Q(fees[m], core.S)
            for r in core.residues(z, l, u, math.gcd(m, 144)):
                if not allowed(m, r):
                    continue
                before[m][r] += v * fee
                saving = extra(z, l, u, caps, m, r) if s and z < 2 else Q()
                after[m][r] += v * (fee - saving)
    corrections = [overlap, pair] + [
        max(before[m].values()) - max(after[m].values()) for m in labels
    ]
    assert min(corrections) >= 0
    credits = [v * 10**15 // weight for v in corrections]
    print(word, n, old, *credits, old + sum(credits), flush=True)
    if at112 == 3:
        assert old + sum(credits) > 0
    else:
        assert old + sum(credits) + 6 < 0


if __name__ == "__main__":
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    print("word tests base excess pair extra336 extra396 extra448 final")
    for word in ("0100100", "0101100"):
        solve(word, B)
