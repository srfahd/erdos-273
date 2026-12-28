from pathlib import Path
import sys
import gzip, json, itertools

pat = Path(__file__).resolve().parents[1]
if not __debug__:
    raise RuntimeError("Enable assertions")
m = 30 if "--30" in sys.argv else 60
rows_kept = 72 if m == 30 else 54
sys.path[:0] = [str(pat / "join210"), str(pat)]
from join210 import check as core
from row270.sieve import A, J
from row270.sieve import histogram
from fractions import Fraction as Q
import collections

counts = collections.Counter()


def mean(a):
    if len(a) > 10:
        # The long inputs are sorted lists with at most two values.
        first = a.count(a[0])
        assert first == len(a) or first + a.count(a[-1]) == len(a)
        return (first * a[0] + (len(a) - first) * a[-1]) / len(a)
    return sum(a, Q()) / len(a)


def challenge(cut, key, l, u, caps):
    s, h, p, j = map(int, key)
    d, e, f = caps
    widths, prec = core.geometry(cut, 0, l, u)[0]
    size0 = len(widths)
    assert 77 <= size0 <= 81 and widths == (widths[0],) * size0 and prec == 5
    H = core.bands(0, l, u, key, d, shorten=m, n=size0)
    w, fee = core.weights(0, l, u, key, caps, size0, keep70=True, shorten=m)
    cells = histogram((widths, prec), A, J)
    trimmed = histogram((widths[:rows_kept], prec), A, J)
    assert all(
        trimmed.get((a, b), (0,))[0] * (size0 - 27)
        == size[0] * ((rows_kept - 27) if b == 1 else (size0 - 27))
        for (a, b), size in cells.items()
    )
    quarters = [q for q in range(8) if q % (2 ** (l - 1)) == u]
    gx, gy, gz = (Q(1000, 1000 - c) for c in caps)

    def val(q, t):
        off = 2 + (m == 30 and not t)
        x = (
            sum(Q(1, a) for a in [5, 125, 25])
            + (t or m != 30) * Q(1, 5)
            + (q % 4 == s) * Q(1, 5)
            + (q % 2 == h and (t or m != 60)) * Q(1, 5)
            + (q % 2 == p) * Q(1, 25)
        )
        b = Q(q % 2 == 0, 7)
        c = Q(1, 11)

        def stay(g, x, p):
            return max(g / p, min(1, g * (1 - x)))

        X = stay(gx, x, 5)
        Y = stay(gy, b, 7)
        J = stay(gy, b + Q(1, 7), 7)
        Z = stay(gz, c, 11)

        def coef(bit, X, g, p):
            return g if bit else (p * X - g) / (p - 1)

        vals = {"adv": 1 - X, None: (X * J + min(X, off * gx / 5) * (Y - J)) * Z}
        for i, k, t in itertools.product((0, 1), repeat=3):
            a = coef(i, X, gx, 5) * coef(k, J, gy, 7)
            if not k:
                a += coef(i, min(X, off * gx / 5), gx, 5) * (Y - J) * 7 / 6
            vals[i, k, t] = a * coef(t, Z, gz, 11)
        return vals

    matrix = [[val(q, t) for q in quarters] for t in (0, 1)]
    for bit in matrix[0][0]:
        rows = [
            sorted((obj[bit] for obj in row), reverse=bit != "adv") for row in matrix
        ]
        for a in range(1 if bit is None else l, 5):
            n = 2 ** (4 - max(a, l))
            bars = [mean(row[0 if bit is None else n // 2 : n]) for row in rows]
            parts = 3 if m == 60 else 9
            for missing in range(parts):
                actual = [bars[int(r % parts != missing)] for r in range(9)]
                actual = sorted(actual, reverse=bit != "adv")
                if missing:
                    assert actual == first
                    continue
                first = actual
                actual = [v for v in actual for _ in range(9)][:size0]
                if bit == "adv":
                    assert H[0][a - 1] == actual[0] and H[1][a - 1] == mean(actual[27:])
                elif bit is None:
                    assert fee[a, False] == actual[0] and fee[a, True] == mean(actual)
                else:
                    assert w[a, bit, False] == actual[0] and w[a, bit, True] == mean(
                        actual[27:]
                    )


cases = set()
groups = ("more",) if "--more" in sys.argv else ("333T", "555T")
for folder in groups:
    paths = sorted((pat / f"private{m}" / folder).glob("*.gz"))
    assert len(paths) == (264 if folder == "more" else 14)
    for path in paths:
        cut, key = path.stem.split("-")
        if folder == "more":
            assert key[3:] == "2"
        for k, v in json.load(gzip.open(path)):
            if k[:2] == ["p", 0]:
                l, u = k[2:4]
                assert (m == 30 or l == 1 or u % 2 == int(key[1])) == any(
                    (m == 30 or q % 2 == int(key[1])) and core.inside(q, l, u)
                    for q in range(4)
                )
                cases.add((cut, key[:4], l, u, tuple(k[4:7])))
                counts[folder] += 1
print("tests", sum(counts.values()), "distinct", len(cases))
for args in sorted(cases):
    challenge(*args)
print("PASS")
