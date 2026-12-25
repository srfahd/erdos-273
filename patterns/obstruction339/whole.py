"""Finite two-prime adaptive grid for the integral mode-0 obstruction."""

import sys
from pathlib import Path
from functools import lru_cache
from itertools import product

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "priorities"))
from barrier import check, active, g, D, F, mass, rows, Pair, S, T

C, x, d = check(0)
assert d["ms"] == {"36": 11, "72": 35}
assert [C.ms[i] for i in [0, 1, 2]] == [21] * 3
assert all(active(z, m) for z in range(3) for m in (28, 88, 112))
assert active(1, 126) and active(2, 198)
grid = set(
    product(
        (0, 200, 248, 400, 449, 600),
        (0, 143, 163, 286, 306, 429),
        (0, 91, 99, 182, 190, 273, 286, 364, 380),
    )
)
grid.update(tuple(line[1:4]) for line in d["caps"])
grid.update([(456, 310, 364), (248, 310, 364), (248, 309, 291)])
assert len(grid) == 346 and all(
    0 <= a <= 800 and 0 <= b <= 857 and 0 <= c <= 909 for a, b, c in grid
)
print("terminal triples", len(grid))
pair = {p: Pair(C.U, g, p) for p in (5, 7, 11)}
A, B, *_ = map(max, zip(*pair[5].labels.values()))
ranks = list(product(range(1, 5), (1, 2)))
cells = {r: [i for i, t in enumerate(T) if t[:2] == r] for r in ranks}
checks = 0
for z in [0, 1, 2, 5]:
    order = sorted(pair[5].labels, key=lambda m: (not active(z, m), m))
    live = [m for m in order if active(z, m)]
    pure = sum(rows.third(C.U, m)[z] for m in g[0][0] if active(z, m))
    if z < 3:
        XA = sum(
            F(1, 3 * m if m == 256 else m) for m in (96, 192, 768, 256) if active(z, m)
        )
        YA = sum(F(6, m) for m in (162, 486) if active(z, m))
        pure -= XA * YA
    base = (pure - F(C.ms[z], C.mod)) * S // 1
    profiles = {}
    for r in ranks:
        profiles[r] = [list(row) for row in pair[5].f]
        for i in range(A * (B + 1)):
            if (min(4, i // (B + 1) + 1), min(2, i % (B + 1))) != r:
                profiles[r][z][i] = 0

    @lru_cache(None)
    def price(r, a, b, c, p, t):
        o = pair[p]
        old = o.f
        o.f = profiles[r]
        o.events.clear()
        cost = o.prices(z, {5: a, 7: b, 11: c}, t, order)
        o.f = old
        low = sum(cost[m] - 1 for m in live)
        high = F(0)
        for h in cells[r]:
            i, j, e, f, k = T[h]
            w = (
                F(C.f[z][(i - 1) * 3 + j], rows.size(i, j))
                * rows.ratio(5, a, e)
                * rows.ratio(7, b, f)
                * rows.ratio(11, c, k)
            )
            high += mass[h] * w * x[z][h]
        return low + high * S // D

    worst = None
    count = 0
    # The terminal caps apply in the joint highest rank.
    Y = (0, 71, 142) if z < 3 else (0,)
    V = (0, 45, 90) if z < 3 else (0,)
    increments = list(product(Y, Y, Y if z == 1 else (0,), V, V if z == 2 else (0,)))
    for a, b, c in sorted(grid):
        for y, w, u, j, k in increments:
            if b < y + w + u or c < j + k:
                continue
            adaptive = y + w + u + j + k > 0
            for p, t in product((5,) if adaptive else (5, 7, 11), (0, 1)):
                score = base
                for A2, B3 in ranks:
                    score += price(
                        (A2, B3),
                        a,
                        b - y * (A2 < 2) - w * (A2 < 4) - u * (B3 < 2),
                        c - j * (A2 < 3) - k * (B3 < 2),
                        p,
                        t,
                    )
                count += 1
                if worst is None or score < worst:
                    worst = score
                    arg = (a, b, c, p, t, y, w, u, j, k)
    print(z, count, worst, arg, flush=True)
    assert worst > 0
    checks += count
assert checks == 86376
print("PASS", checks)
