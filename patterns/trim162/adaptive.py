"""Numerical proposal search, using a local descent in the three low caps."""

from collections import defaultdict
from itertools import product

pools = defaultdict(list)


def separate(model, pos, x, order, menu, fast):
    # The non-mixed price minus demand is multiaffine in gamma_i-1.
    # Recover its eight coefficients from values at the corners.
    if fast:
        # Heuristic ranking only. Keep the positive prefix to score the
        # trial caps, then replay the full order when adding each row.
        model.pars[5, 0][0] = max(1, int(sum(x > 1e-10)))

    def at(c):
        r, b = model.low(pos, c)
        return sum(v * model.x[j] for j, v in r.items()) - b

    x0, y, z, k, r, h, f, b = (at(c) for c in product((0, 500), repeat=3))
    b = b - f - h - k + r + z + y - x0
    f, h, k = f - z - r + x0, h - r - y + x0, k - z - y + x0
    r, z, y = r - x0, z - x0, y - x0
    seen = {}

    def score(c):
        if c in seen:
            return seen[c], c
        i, j, l = (u / (1000 - u) for u in c)
        val = x0 + y * l + j * (z + k * l) + i * (r + h * l + j * (f + b * l))
        if val < 0:
            if fast:
                model.out.fill(0.0)
            val += x @ model.evaluate(pos, c, order)
        seen[c] = val
        return val, c

    pool = pools[pos]
    cand = sorted(score(c) for c in list(menu) + pool)
    taken = []
    for val, c in cand:
        if len(taken) >= (2 if fast else 3):
            break
        if any(sum(abs(i - j) for i, j in zip(c, c0)) < 80 for c0 in taken):
            continue
        taken.append(c)
        for step in (75, 30, 12, 5, 2, 1):
            for _ in range(4):
                old = c
                val, c = min(
                    [(val, c)]
                    + [
                        score(c[:i] + (u,) + c[i + 1 :])
                        for i, L in enumerate((800, 857, 909))
                        for u in (c[i] - step, c[i] + step)
                        if 0 <= u <= L
                    ]
                )
                if old == c:
                    break
    pool[:] = [c for c in sorted(seen, key=seen.get)[:18]]
    if fast:
        model.pars[5, 0][0] = len(x)
    keep = []
    for c in (sorted(seen, key=seen.get) if fast else pool):
        if seen[c] >= -1e-6 or len(keep) >= (7 if fast else 4):
            break
        if any(
            sum(abs(i - j) for i, j in zip(c, c0)) < (30 if fast else 15) for c0 in keep
        ):
            continue
        keep.append(c)
        model.add(pos, c, order)
