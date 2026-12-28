"""Change only the active target count in rank one at five."""

from functools import lru_cache
from itertools import product
from math import lcm, prod
import gzip, json, sys

from replay import (
    core,
    files,
    decode,
    histogram,
    A,
    J,
    mixed,
    strips,
    experiment,
    corrected,
)
from kernel import depth, area, S

if not __debug__:
    raise RuntimeError("Enable assertions")

P, Q, R = (p**d for p, d in zip((5, 7, 11), depth))


@lru_cache(4)
def effect(caps):
    # All lengths use the integer scales of rederive339/kernel.py.
    i, j, d = caps
    one = 160 * P
    V, W = Q * (1000 - j), R * (1000 - d)
    v = 1000 * (Q // 7)
    types = {(b, c) for _, _, a, b, c in mixed.values() if a <= 1 and b and c}
    grid = list(
        product(
            {0, V} | {1000 * (Q // 7**b) for b, c in types},
            {0, W} | {1000 * (R // 11**c) for b, c in types},
        )
    )
    base = tuple(-s * R * d - t * Q * j for s, t in grid)
    extra = tuple(v * t for s, t in grid)
    changes = {}
    for _, _, a, b, c in mixed.values():
        if a <= 1 and (b or c):
            dv, dw = 1000 * (Q // 7**b), 1000 * (R // 11**c)
            changes[b, c] = tuple(
                s * dw if not b else t * dv if not c else min(s, dv) * min(t, dw)
                for s, t in grid
            )

    @lru_cache(50000)
    def score(values, count):
        return max(a + count * b for a, b in zip(values, extra))

    def band(values, count, balance):
        effective = max(0, count * one + min(balance, 0))
        whole, frac = divmod(effective, one)
        return (one - frac) * score(values, whole) + frac * score(values, whole + 1)

    def adjust(active, order, mult, correction):
        values = base
        balance, count, last = -P * i, 0, 0
        present = False
        for n in order:
            if n not in active:
                continue
            a, b, c = active[n]
            if not (b or c):
                balance += 1000 * (P // 5**a)
            elif a > 1:
                continue
            elif (a, b, c) == (1, 1, 0):
                count += 1
                if n == 70:
                    present = True
            else:
                values = tuple(map(int.__add__, values, changes[b, c]))
            if present:
                delta = band(values, count, balance) - band(values, count - 1, balance)
                assert delta >= 0
                correction[n] += mult * (delta - last)
                last = delta

    return adjust


def direct150(req, divisor):
    shape, caps, order, bands = req
    scale = lcm(*(x.denominator for line in bands for x in line))
    denom = area * prod(w * (1000 - c) for w, c in zip((P, Q, R), caps))
    correction = dict.fromkeys(order, 0)
    adjust = effect(caps)
    events = []
    for (a, b), (n, _) in histogram(shape, A, J).items():
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        assert active[70] == (1, 1, 0)
        events.append((n * scale * denom, active))
        adjust(active, order, n * scale, correction)
    for b, a, n, active in strips(shape):
        assert 70 not in active
        if bands[b][a]:
            events.append((-n * int(bands[b][a] * scale) * denom, active))
    gross = experiment(caps, 5, 0)(order, events)
    assert min(gross.values()) >= 0 and not any(g % S for g in gross.values())
    cost = {}
    for m in order:
        top = divisor * gross[m] - S * correction[m]
        assert top >= 0
        cost[m] = -((-top) // (divisor * scale * denom))
    return cost


def run():
    assert set(sys.argv[1:]) <= {"--fast"}
    seen = set()
    tests = 0
    for p in files("G150"):
        cut, key, _ = decode(p)
        for k, _ in json.load(gzip.open(p)):
            if k[0] != "p" or k[1] != 0 or k[4] > 448:
                continue
            req, flag = core.request(cut, k, key)
            assert not flag
            tests += 1
            qs = [q for q in range(8) if q % (2 ** (k[2] - 1)) == k[3]]
            divisor = 2 if all(q % 2 for q in qs) else 4
            if (req, divisor) in seen:
                continue
            seen.add((req, divisor))
            direct = direct150(req, divisor)
            combined = corrected(req, flag, "G150", k[1:4])
            assert len(direct) == len(combined) == 517
            assert all(0 <= combined[m] - v <= 1 for m, v in direct.items())
        print(p.stem, tests, len(seen), flush=True)
    print("PASS")


if __name__ == "__main__":
    run()
