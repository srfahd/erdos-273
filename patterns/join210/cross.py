"""Cross-check the shared digit with the ordinary kernel and a rank-one correction."""

import gzip
import json
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import product
from math import lcm, prod
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check import files, here, request, special
from kernel import A, J, S, area, depth, experiment, mixed
from row270.sieve import histogram

P, Q, R = (p**d for p, d in zip((5, 7, 11), depth))


@lru_cache(4)
def shift(caps):
    # Clearing denominators by L V W. A full singleton band has width
    # one = (4/25)*gamma_5 on the L scale.
    i, j, d = caps
    one = 160 * P
    V, W = Q * (1000 - j), R * (1000 - d)
    v = 1000 * (Q // 7)
    types = sorted({(b, c) for _, _, a, b, c in mixed.values() if a <= 1 and b and c})
    grid = list(product(
        {0, V} | {1000 * (Q // 7**b) for b, c in types},
        {0, W} | {1000 * (R // 11**c) for b, c in types},
    ))
    base = tuple(-s * R * d + t * (v - Q * j) for s, t in grid)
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
    def jump(grid_values):
        return max(map(int.__add__, grid_values, extra)) - max(grid_values)

    def adjust(active, order, mult, correction):
        # If 210 is moved to depth two at five, the ordinary kernel
        # is exact on ranks other than one. At rank one it has one
        # preinserted target. The prefix correction is
        # gamma_5*lambda*(1-L)_+*(F(C+2)-F(C+1)).
        grid_values = base
        length = one - P * i
        last = 0
        for n in order:
            if n not in active or n == 210:
                continue
            a, b, c = active[n]
            if n != 70:
                if not (b or c):
                    if length >= one:
                        continue
                    length += 1000 * (P // 5**a)
                elif a > 1:
                    continue
                else:
                    grid_values = tuple(map(int.__add__, grid_values, changes[b, c]))
            value = max(0, min(one, length)) * jump(grid_values)
            correction[n] += mult * (value - last)
            last = value
    return adjust


def alternative(req):
    shape, caps, order, bands = req
    scale = lcm(*(h.denominator for line in bands for h in line))
    denom = area * prod(w * (1000 - c) for w, c in zip((P, Q, R), caps))
    first = (70, 210) + tuple(m for m in order if m not in (70, 210))
    events, correction = [], dict.fromkeys(order, 0)
    adjust = shift(caps)
    for (a, b), (n, _) in histogram(shape, A, J).items():
        if not n:
            continue
        H = bands[int(b == 1)][min(a, 4) - 1]
        active = {m: t[2:] for m, t in mixed.items() if t[0] <= a and t[1] <= b}
        assert active[70] == active[210] == (1, 1, 0)
        active[210] = (2, 1, 0)
        adjust(active, first, n * scale, correction)
        # Scale the entire ordinary computation so the first rounding
        # is exact, even on signed events.
        events.append((n * scale * denom, active))
        if H:
            plain = {m: t for m, t in active.items() if not t[0]}
            events.append((-n * int(H * scale) * denom, plain))
    gross = experiment(caps, 5, 0)(first, events)
    gross[70] += gross[210]
    gross[210] = 0
    assert min(gross.values()) >= 0 and not any(g % S for g in gross.values())
    return {
        m: -(-(gross[m] + S * correction[m]) // (scale * denom))
        for m in order
    }


def compare(req):
    left, right = alternative(req), special(req)
    assert left == right, [(m, left[m], right[m]) for m in left if left[m] != right[m]]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    jobs = set()
    for path in files(here):
        cut, key = path.stem.split("-")
        for record, _ in json.load(gzip.open(path)):
            if record[0] != "p":
                continue
            req, flag = request(cut, record, key)
            if flag:
                jobs.add(req)
    print("shared-digit jobs", len(jobs), flush=True)
    with ProcessPoolExecutor(max_workers=int(sys.argv[1])) as pool:
        for _ in pool.map(compare, sorted(jobs), chunksize=4):
            pass
    print("matched prices", len(jobs) * len(mixed))
    print("PASS")
