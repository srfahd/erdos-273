"""Check orbit coverage, the eighths and the sorting of ninths."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from align70L import check as a

u = a.u


def orbit(r, y180, y126, j378, j270):
    def flags(z, j):
        return (
            z == 0 and j % 3 == y180,
            z == 1 and j % 3 == y126,
            z == 1 and j == j378,
            z == r and j == j270,
        )

    def thirds(z):
        return tuple(
            sorted(tuple(sorted(flags(z, j) for j in range(y, 9, 3))) for y in range(3))
        )

    return thirds(0), thirds(1)


def inventory():
    reps = {orbit(*p, 0): p for p in a.positions}
    assert len(reps) == len(a.positions) == 9
    counts = Counter()
    for r, y180, y126, j378, j270, y198 in product(
        range(2), range(3), range(3), range(9), range(9), range(3)
    ):
        if r == 0 and j378 % 3 != y126:
            continue
        p = reps[orbit(r, y180, y126, j378, j270)]
        counts[p] += 1
        r198 = (10, 4, 16)[y198]
        assert r198 % 9 == 1 + 3 * y198
        assert u.allowed(198, r198, a.params(p), None, "555T")
    assert set(counts) == set(a.positions)
    assert sum(counts.values()) == 2916
    print("r y180 y126 j378 placements")
    for p in a.positions:
        print(*p, counts[p])


def band(seq, i):
    end = 16 >> i
    return sum(seq[end // 2 : end], Q()) / (end - end // 2)


def matrix(z, q, j, caps, code):
    L, b, c = a.lengths(z, q, j, code)
    d, e, f = caps
    M = max(Q(200, 1000 - d), min(Q(1), Q(1000 - L, 1000 - d)))
    N = min(Q(1), Q(1000 * (7 - b), 7 * (1000 - e)))
    R = min(Q(1), Q(1000 * (11 - c), 11 * (1000 - f)))
    if z == 1:
        assert 11 * f >= 3000 and c == 2 and R == 1
        N1 = min(Q(1), Q(1000 * (6 - b), 7 * (1000 - e)))
    else:
        N1 = N
    v, w, t = Q(200, 1000 - d), Q(1000, 7 * (1000 - e)), Q(1000, 11 * (1000 - f))
    T = min(M, 2 * v)
    assert v <= T <= M <= 1 and w <= N1 <= N <= 1 and t <= R <= 1
    H, U, V, J, _ = u.physical(z, q, j, caps, code)
    assert (M, N, R) == (1 - H, 1 - U, 1 - V)
    assert J == (M - T) * (N - N1)
    out = {"mass": M, "pure": (T * N + (M - T) * N1) * R}
    rank_one = z == 0 and code[4] == 1
    if rank_one:
        assert max(0, L - 800) == 88 * (q % 4 == 1)
    if z == 1:
        out["event"], out["plain"] = T - v, M - T
    for i, k, h in product(range(2 + rank_one), range(2), range(2)):
        if i and k:
            D = Q(1)
        elif i:
            D = (N - w) / (1 - w)
        elif k:
            D = (M - v) / (1 - v)
        else:
            D = ((T - v) * (N - w) + (M - T) * (N1 - w)) / ((1 - v) * (1 - w))
        if i == 2:
            D *= 1 - Q(max(0, L - 800), 160)
        if not h:
            D *= (R - t) / (1 - t)
        out[i, k, h] = D
    assert all(0 <= x <= 1 for x in out.values())
    return out


def verify(pos, test):
    _, z, level, u0, d, e, f, _ = test
    code = a.params(pos)
    caps = (d, e, f)
    qs = [q for q in range(8) if q % (1 << (level - 1)) == u0]
    rows = [[matrix(z, q, j, caps, code) for q in qs] for j in range(9)]
    H, W, pure = u.core.factors(z, level, u0, caps, code)
    if z == 1:
        plus, plain = u.bands(level, u0, caps, code)
    for k in rows[0][0]:
        table = [sorted((p[k] for p in row), reverse=True) for row in rows]
        for i in range(1, 5):
            if k == "pure":
                n = min(len(qs), 16 >> i)
                s = sorted(sum(row[:n], Q()) / n for row in table)
            else:
                if i < level:
                    continue
                s = sorted(band(row, i) for row in table)
            assert s[-1] == s[-4]
            inner, outer = s[-1], sum(s[:6], Q()) / 6
            if k == "pure":
                assert pure[i, False] == inner and pure[i, True] == sum(s, Q()) / 9
            elif k == "mass":
                assert H[0][i - 1] == 1 - inner and H[1][i - 1] == 1 - outer
            elif k == "event":
                assert plus[0][i - 1] == 1 - v5(caps) - inner
                assert plus[1][i - 1] == 1 - v5(caps) - outer
            elif k == "plain":
                assert plain[0][i - 1] == inner and plain[1][i - 1] == outer
            else:
                assert W[k, i, False] == inner and W[k, i, True] == outer
    return len(qs) * 9


def v5(caps):
    return Q(200, 1000 - caps[0])


def audit():
    inventory()
    a.install()
    tests = cells = 0
    for pos in a.positions:
        for k, _ in a.certificate(pos[0]):
            if k[0] == "p" and k[1] < 2:
                tests += 1
                cells += verify(pos, k)
    print("large tests", tests, "physical cells", cells)
    scores = []
    for mode in ("fast", "signed"):
        lines = (here / (mode + ".txt")).read_text().splitlines()
        assert len(lines) == len(a.positions) + 2
        batch = []
        total = 0
        for expected, line in zip(a.positions, lines[1:-1]):
            *pos, n, margin = map(int, line.split())
            assert tuple(pos) == expected
            assert n == sum(k[0] == "p" for k, _ in a.certificate(pos[0]))
            assert margin > 0
            total += n
            batch.append(margin)
        assert lines[-1] == f"PASS {len(batch)} {total} {min(batch)}"
        scores.append(batch)
    print("minima", *(min(s) for s in scores))
    print("PASS")


if __name__ == "__main__":
    audit()
