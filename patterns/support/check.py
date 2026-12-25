"""Bounds from the per-prime inequalities of Notes 7 and 8. No optimizer."""

from fractions import Fraction
from pathlib import Path
from math import isqrt
import gzip, json, sys

if not __debug__:
    raise ValueError("assertions required")
here = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve().parent / "notes-07-08"
S = 10**16
PS = [p for p in range(2, 8201) if all(p % d for d in range(2, isqrt(p) + 1))]


def read(path, ps, w):
    r = [list(map(int, l.split())) for l in path.read_text().splitlines()]
    assert [v[0] for v in r] == ps
    assert all(len(v) == 1 + w and min(v) >= 0 for v in r)
    return {p: v for p, *v in r}


note = root / "note7"
a = read(note / "principal.txt", PS[5:35], 96)
b = read(note / "middle.txt", PS[35:101], 97)
c = read(note / "outer.txt", PS[101:], 97)
gains = read(note / "gains.txt", [p for p in PS if 13 <= p <= 61], 13)
jd = read(root / "supplement/joint.txt", [p for p in PS if 151 <= p <= 313], 96)
table = []
for p in PS[5:]:
    k, err = (
        (a[p], 0)
        if p in a
        else ((b if p in b else c)[p][:96], (b if p in b else c)[p][-1])
    )
    if p in jd:
        k = [x - y for x, y in zip(k, jd[p])]
    assert min(k) >= 0
    table.append((p, k, err, gains.get(p, [])))
cap, rest = S // 2500, 404294946339


def raw(path):
    return [list(map(int, l.split())) for l in path.read_text().splitlines()]


def dot(a, b):
    assert not b or len(a) == len(b)
    return sum(map(int.__mul__, a, b))


UNIT = 1024
logfee = {p: (p**UNIT).bit_length() - 1 for p in PS[5:]}


def below_limit(eligible, far, farfee, req, budget, pos=0):
    # Can the remaining items and a divisible outside supply meet req?
    if budget < 0:
        return False
    if req <= 0:
        return True
    left = budget
    need = req
    for i in range(pos, len(eligible)):
        v, f = eligible[i]
        if f > left:
            if need * f > v * left:
                return False
            break
        left -= f
        need -= v
    else:
        return need * farfee <= left * far
    v, f = eligible[pos]
    return below_limit(
        eligible, far, farfee, req - v, budget - f, pos + 1
    ) or below_limit(eligible, far, farfee, req, budget, pos + 1)


def charge(prices, far, target, limit):
    # Does every support need a prime >= p?
    deficit = target
    for v, p in prices:
        if deficit <= v:
            break
        deficit -= v
    else:
        raise ValueError("prefix extends beyond explicit table")
    # Weighted count, allowing the entire distant budget at constant price per unit.
    balance = target
    count = 0
    for u in sorted((v for v, q in prices if v > far), reverse=True):
        if balance <= u:
            break
        balance -= u
        count += 1
    else:
        count += (balance - 1) // far
        balance = (balance - 1) % far + 1
    # Lower bound on the sum of log fees. Allow fractional purchases.
    cost = 0
    farfee = 13 * UNIT
    eligible = [(v, logfee[q]) for v, q in prices if v * farfee > far * logfee[q]]
    eligible.sort(key=lambda t: Fraction(*t), reverse=True)
    if limit:
        assert not below_limit(eligible, far, farfee, target, limit - 1)
    for v, f in eligible:
        if target <= v:
            break
        cost += f
        target -= v
    else:
        v, f = far, farfee
    cost += -(-target * f // v)
    return p, deficit, count + 1, balance, cost


def calculate(demand, w, u, limit=0):
    assert len(w) == 96 and len(u) == 13 and min(w + u) >= 0
    peak = max(w)
    target = demand - rest * peak
    prices = [(dot(w, k) + e * peak - dot(u, g), q) for q, k, e, g in table]
    assert min(prices)[0] >= 0 and peak > 0 and target > 0
    return charge(prices, cap * peak, target, limit)


def show(data, scale, limit=0):
    p, gap, case = min((q, d, c) for c, (q, d, *_) in data)
    n, left, row = min((n, l, c) for c, (_, _, n, l, k) in data)
    k, where = min((k, c) for c, (*_, k) in data)
    assert gap > 0 and left > 0
    print("first possible prime", p, "gap", gap, "at", case)
    print("groups", n, "gap", left, "at", row)
    print("fractional log fee", k, "at", where)
    k = max(k, limit)
    print("certified fee", k)
    # Find the largest integer multiple of 10^(e-3) certified by the fractional log bound.
    t = (55440**UNIT) << k
    e = 0
    while (10 ** (e + 1)) ** UNIT <= t:
        e += 1
    unit = 10 ** (e - 3)
    a, b = 1000, 10000
    while b - a > 1:
        m = (a + b) // 2
        if (m * unit) ** UNIT <= t:
            a = m
        else:
            b = m
    print("period >=", a, "*", f"10^{e-3}", "gaps in units 1/", scale)
    return p, n, k


def allframes():
    A = raw(note / "combined.txt")
    B = raw(root / "supplement/low.txt")
    assert len(A) == len(B) == 671 and sorted(set(r[0] for r in A)) == list(range(68))
    assert len(set(tuple(r[:2]) for r in A)) == 671
    data = []
    for r, y in zip(A, B):
        h, j, _, target, *x = r
        assert y[:2] == [h, j] and y[2] >= 0
        data.append(((h, j), calculate(S * (target + y[2]), x[:96], x[96:], 207404)))
    p, n, k = show(data, S * S, 207404)
    assert p >= 173 and n >= 33 and k >= 207404


def single():
    sys.path.insert(0, str(here.parent / "case339"))
    from roots import verify

    for name in ("numplain", "periodplain"):
        with gzip.open(here / (name + ".json.gz"), "rt") as f:
            cert = json.load(f)
        demand, add, norm = verify(cert, {10: 0}, True)
        size = 10**14
        w = [-(-r * size // norm) for r in add]
        limit = 409139 if name == "periodplain" else 0
        out = calculate(demand * size // norm, w, [0] * 13, limit)
        p, n, k = show([(name, out)], S * size, limit)
        assert p >= 311 and (n >= 57 if name == "numplain" else k >= 409139)


if __name__ == "__main__":
    allframes()
    if "--global-only" not in sys.argv:
        single()
    print("PASS")
