"""Fix the mode-0 high vector and test both choices of the half at 28."""

from collections import defaultdict
from pathlib import Path
import math, gzip, json, sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "priorities"))
from barrier import check, active, g, D, F, mass, rows, Pair, Check, S, T
import low

C, x, d = check(0)
assert d["ms"] == {"36": 11, "72": 35}
halves = [
    Check(rows.Domain([t for t in C.U if t // 2 % 2 == u], 4, 2), g) for u in range(2)
]
rem = low.remainders()
menu = json.loads((here / "halfdata.json").read_text())["menu"]
pairs = {}


def verify(cert, f):
    norm = 0
    demand = base = remainder = F(0)
    rates = defaultdict(F)
    weights = defaultdict(F)
    price = defaultdict(F)
    for (tag, z, u, cap, order), v in cert:
        assert tag == "p" and type(v) == int and v > 0
        assert z in (0, 1, 2) and u in (0, 1)
        assert cap in menu[str(z)]
        assert all(type(y) == int for y in cap + order)
        i, j, k, p, t = cap
        assert (
            p in (5, 7, 11)
            and t in (0, 1)
            and 0 <= i <= 800
            and 0 <= j <= 857
            and 0 <= k <= 909
        )
        B = halves[u]
        if (u, p) not in pairs:
            pairs[u, p] = Pair(B.U, g, p)
        pair = pairs[u, p]
        assert sorted(order) == sorted(pair.labels)
        vals = pair.prices(z, {5: i, 7: j, 11: k}, t, order)
        vals.update((m, l[z]) for m, l in B.V.items())
        assert set(vals) == C.labels
        for m, a in vals.items():
            if active(z, m):
                fee = F(a, S)
                price[u, m] += v * fee
        demand += v * F(B.ms[z], 144)
        norm += v
        for l, w in enumerate(rows.tailweights(B.f[z], i, j, k)):
            mult = v * mass[l] * w / D
            base += mult * x[z][l if u else l % 24]
            weights[z if T[l][1] else 0, l] += (1 - 2 * u) * mult
        for b in low.RAD:
            rates[z, u, b] += v * math.prod(
                F(1000, 1000 - h) for q, h in zip((5, 7, 11), (i, j, k)) if b % q == 0
            )
    remainder = sum(
        r
        * max(
            sum(rates[z, u, b] for z in zs)
            for zs in ([(0,), (1,), (2,)] if j else [(0, 1, 2)])
            for u in range(2)
        )
        for (j, b), r in rem.items()
    )
    high = base + sum(
        max(0, w) * (x[z][l] - x[z][l % 24]) for (z, l), w in weights.items()
    )
    lowfee = price[1 - f, 28] + sum(
        (price[0, m] + price[1, m] if m % 4 else max(price[0, m], price[1, m]))
        for m in C.labels
        if m != 28
    )
    gap = (demand - lowfee - high) / norm
    print(
        "half",
        1 - f,
        "tests",
        len(cert),
        "margin",
        gap * 10**15 // 1,
        "allowing remainder",
        (gap - remainder / norm) * 10**15 // 1,
    )
    assert gap > remainder / norm


with gzip.open(here / "branch.json.gz", "rt") as fi:
    left, right = json.load(fi)
verify(left, 0)
verify(right, 1)
print("PASS")
