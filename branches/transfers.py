"""Per-state capacities for transfers between original multi-index B labels."""

from collections import Counter
from functools import lru_cache
from math import gcd, isqrt


@lru_cache(None)
def possible(n):
    for p in (
        2,
        3,
        5,
        7,
        11,
        13,
        17,
        19,
        23,
        29,
        31,
        37,
        41,
        43,
        47,
        53,
        59,
        61,
        67,
        71,
        73,
        79,
        83,
        89,
        97,
        101,
        103,
        107,
        109,
        113,
        127,
    ):
        if n % p == 0 and n != p:
            return False
    return pow(2, n - 1, n) == 1


def transfers(stages, H, T=840, last=23):
    """Append this to adaptive.check.encode, preserving its order of labels."""
    lines = iter(stages.splitlines())
    ps = [(p, 100, 100) for p in (2, 3, 5, 7)]
    index = 0
    out = []
    denom = Counter(gcd(x // 2, 8) * gcd(x // 3, 3) * gcd(x, 35) for x in range(5040))
    for line in lines:
        q, a, b, _, _ = map(int, line.split())
        if q > last:
            break
        assert q <= 37 and T <= 10000
        label = {}
        for _ in range(int(next(lines).split()[1])):
            d, key, n, *_ = map(int, next(lines).split())
            if n > 1:
                if d == 6:
                    label[key] = index
                index += 1
        for line in lines:
            if line == "END":
                break
        for t in range(1, T + 1):
            n = 2 * t
            w = 10**18
            for p, x, y in ps:
                z = 0
                while n % p == 0:
                    n //= p
                    w = w * (x if z == 0 else y if z == 1 else 100) // (100 * p)
                    z += 1
                w = w * (100 * p - (x if z == 0 else y if z == 1 else 100)) // (100 * p)
            if n != 1:
                continue
            ds = sorted(
                {d for j in range(1, isqrt(t) + 1) if t % j == 0 for d in (j, t // j)}
            )
            B = [j for j in ds if possible(6 * j * q + 1)]
            A = sum(j % 3 != 0 and possible(2 * j * q + 1) for j in ds)
            due = min(len(B) * a, (len(B) + A) * a - (a - 100) * q)
            if due <= 0 or due == len(B) * a:
                continue
            g = gcd(t, 840)
            unit = H * (2 * w) // (denom[g] * 10**18 * 100 * q)
            terms = []
            for j in B:
                pay = min(due, a)
                due -= pay
                if j in label:
                    assert 0 < j <= 50
                    terms.append((label[j], unit * pay, unit * (a - pay)))
            if any(x[1] for x in terms) and any(x[2] for x in terms) and len(terms) > 1:
                out.append(
                    " ".join(map(str, (g, len(terms), *(k for e in terms for k in e))))
                )
        ps.append((q, a, b))
    return str(len(out)) + "\n" + "\n".join(out) + "\n"
