"""Exact quarter comparison for a shared 5-digit of 70 and 210 in F1."""

from pathlib import Path
from functools import cache
from concurrent.futures import ProcessPoolExecutor
from itertools import chain, product
from collections import Counter
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent

sys.path[:0] = [str(here.parent), str(here.parent / "quarter66")]
from quarter66.confirm import (
    Q,
    S,
    P,
    mixed,
    cells,
    tail,
    tables,
    forms,
    mass,
    high_total,
    group,
    high_profile,
    refined_profile,
    revised,
    gcd,
    prod,
    arms,
    base,
    inside,
    positions,
)

from smallpair.domain import geometry, retained

if "--paired" in sys.argv:
    from digit210.speclib import shared_price as special
else:
    from double import special

grid = "555T" if "--555T" in sys.argv else "333T"
if grid == "555T":
    here = here / grid

if "--fast" in sys.argv:
    from all270.signed import task
else:
    from row270.sieve import task


def files(here):
    seen = Counter()
    for q40, h60, h100 in product(range(4), range(2), range(2)):
        for m198, m270 in product((0, 1, 3, 5), repeat=2):
            code = f"{q40%2}{h60}{h100}"
            if code in ("101", "111"):
                code += str(min(3, m270))
                if m270 == 0:
                    code += "Y" if m198 == 1 else "N"
            else:
                code += "2"
            seen[grid + "-" + code] += 1
    assert len(seen) == 14 and sum(seen.values()) == 256
    entries = sorted(here.glob("*.gz"))
    assert {p.stem for p in entries} == set(seen)
    return entries


def compute_price(job):
    req, flag = job
    return special(req) if flag else task(req)


@cache
def bands(z, l, u, key, i, omit40=None, shorten=None, n=81):
    # Inner and outer ternary strips. Binary ranks 1, 2, 3 and >=4.
    if z > 1:
        return ((Q(),) * 4,) * 2
    s, h, p, j = map(int, key)

    def widths(y):
        return sorted(
            208
            + 240 * (z == 0)
            - 200 * (z == 0 and shorten == 30 and y == 0)
            + 200 * (q == s and z != omit40)
            + 200 * (z == 0 and q % 2 == h and (shorten != 60 or y >= 3))
            + 40 * (q % 2 == p)
            for q in range(4)
            if inside(q, l, u)
        )

    def band(extra, y=0):
        rows = [Q(max(0, min(w + extra, 800) - i), 1000 - i) for w in widths(y)]
        return (
            sum(rows[2:], Q()) / 2 if l == 1 else Q(),
            rows[1] if l < 3 else Q(),
            rows[0],
            rows[0],
        )

    lo = band(0)
    if z == 0 and shorten:
        assert 77 <= n <= 81 and shorten in (30, 60)
        return lo, band(0, 3)
    hi = band(200 if z == j else 0)
    return lo, tuple((45 * a + (n - 72) * b) / (n - 27) for a, b in zip(lo, hi))


def request(cut, k, key, omit40=None, shared40=False, shorten=None, physical=None):
    tag, z, l, u, i, j, d, order = k
    assert tag == "p" and all(type(v) == int for v in k[1:-1])
    assert all(0 <= q * n <= 1000 * (q - 1) for q, n in zip(P, (i, j, d)))
    assert sorted(order) == sorted(mixed) and all(type(m) == int for m in order)
    shape = geometry(cut, z, l, u)[0]
    H = bands(z, l, u, key[:4], i, omit40, shorten, n=len(shape[0]))
    if physical is not None and z < 2:
        assert key in ("1010Y", "1011Y", "1110Y", "1111", "1111N", "1111Y")
        assert omit40 is shorten is None and not shared40
        H, _ = physical.loss(z, l, u, i, len(shape[0]))
    flag = z == 1 and j <= 714 and not (shared40 and l == 3 and u == int(key[0]))
    return (shape, (i, j, d), tuple(order), H), flag


@cache
def weights(
    z,
    l,
    u,
    key,
    caps,
    n,
    keep70=False,
    omit40=None,
    shorten=None,
    boost=False,
    align112=False,
    physical=None,
):
    assert 77 <= n <= 81
    s, h, p, j = map(int, key[:4])
    qs = [q for q in range(8) if inside(q, l, u)]
    den = tuple(1000 - y for y in caps)
    d, e, f = den

    def cell(q, y, X):
        a = (
            208
            + 240 * (z == 0)
            - 200 * (z == 0 and shorten == 30 and y == 0)
            + 200 * (q % 4 == s and z != omit40)
            + 200 * (z == 0 and q % 2 == h and (shorten != 60 or y >= 3))
            + 40 * (q % 2 == p)
            + 200 * (z == j and y == X and not (z == 0 and shorten))
        )
        b = (q % 2 == 0) + z * (1 + (y % 3 == 0))
        if physical is not None:
            assert key in ("1010", "1011", "1110", "1111") and align112
            a += physical.extra(z, q, (y - X) % 9)
            if z == 1 and q == getattr(physical, "q336", None):
                b += 1
        if align112 and q == 0:
            b += 1
        c = 1 + z
        # A, B and C scale 1-H by p*(1000-cap). G uses b+2/7.
        A = max(1000, min(d * 5, 5000 - 5 * a))
        B = max(1000, min(e * 7, 7000 - 1000 * b))
        C = max(1000, min(f * 11, 11000 - 1000 * c))
        G = max(1000, min(e * 7, 5000 - 1000 * b))
        bonus = max(0, A - 3000) * (B - G) if z == 1 else 0
        if z == 0 and keep70:
            # One target at 7 on the digit of 70. 10 and 30
            # exclude two distinct digits of 5 other than its own.
            G = max(1000, min(e * 7, 6000 - 1000 * b))
            outside = 3 if shorten == 30 and y == 0 else 2
            bonus = max(0, A - 1000 * outside) * (B - G)
        if boost:
            assert keep70 and omit40 is None and shorten is None
            outside = 2 + z - (q % 4 == s) - (z == h == q % 2 == 0)
            bonus = max(0, A - 1000 * max(1, outside)) * (B - G)
        if physical is not None and getattr(physical, "fractional", False):
            assert key == "1111" and align112 and boost
            assert (physical.region, physical.half, physical.third) == (0, 0, 0)
            # Width off G in units of gamma_5 / 5000.
            width = 2000 + z * 1000 - 1000 * (q % 4 == 1) - 200 * (q % 2)
            if z == 0:
                width -= 200
                if y % 3 == 0 and q % 2 == 0:
                    width = 1000
            bonus = max(0, A - max(1000, width)) * (B - G)
        return A, B, C, bonus

    ans, fees = Counter(), Counter()
    # With a marked third of 180 retain all three positions relative to 126.
    options = 3 if physical is not None else 2
    for X in range(options if z == j == 1 else 1):
        rows = [[cell(q, y, X) for q in qs] for y in range(9)]
        for bits in product(range(2), repeat=3):
            i, k, t = bits
            sc = prod(x * (1 if ind else p - 1) for x, ind, p in zip(den, bits, P))

            def value(A, B, C, b):
                return (
                    (1000 if i else A - 1000) * (1000 if k else B - 1000)
                    - (b if not i + k else 0)
                ) * (1000 if t else C - 1000)

            cols = [sorted((value(*c) for c in r), reverse=True) for r in rows]
            for a in range(l, 5):
                w = 2 ** (4 - a)
                vals = sorted(sum(r[w // 2 : w]) for r in cols)
                D = sc * max(1, w // 2)
                ans[a, bits, False] = max(ans[a, bits, False], Q(vals[-1], D))
                ans[a, bits, True] = max(
                    ans[a, bits, True],
                    Q(sum(vals[:6]) * 9 - vals[0] * (81 - n), (n - 27) * D),
                )
        cols = [
            sorted(((A * B - b) * C for A, B, C, b in r), reverse=True) for r in rows
        ]
        for a in range(1, 5):
            w = 2 ** (4 - max(a, l))
            D = 5 * 7 * 11 * d * e * f * w
            vals = sorted(sum(r[:w]) for r in cols)
            fees[a, False] = max(fees[a, False], Q(vals[-1], D))
            fees[a, True] = max(
                fees[a, True], Q(9 * sum(vals) - vals[0] * (81 - n), n * D)
            )
    return ans, fees


def low(
    cut,
    key,
    L,
    R,
    parity112=None,
    outside96=False,
    large96=False,
    large108=False,
    large192=False,
    zero192=False,
    large256=False,
    parity352=None,
    parity448=None,
    physical=None,
    location396=None,
    outside330=False,
    inside330=False,
    one192=False,
    in_one=None,
):
    if large256:
        assert cut.endswith(("O", "U")) and 256 in retained(cut)
    if one192:
        assert cut in ("333O", "555O") and 192 in retained(cut)
    if large192 or zero192:
        assert cut.endswith("O") and 192 in retained(cut)
    if large108:
        assert not large96 and cut in ("0S", "10", "11", "1S") and 108 in retained(cut)
    if large96:
        assert cut in ("35X", "53X", "0S", "10", "11", "1S") and 96 in retained(cut)
    if outside96:
        assert cut in ("330", "550") and 96 in retained(cut)
    ss, h, pp, j = map(int, key[:4])
    even = {10, 22, 28, 40, 70, 100, 250}
    assert all(77 <= len(geometry(cut, z, 1, 0)[0][0]) <= 81 for z in (0, 1))
    if cut.endswith("D") or large256:
        even.add(256)

    def admitted(m, r):
        z = 3 * (r % 2) + r % 3
        if in_one is not None and m in (180, 240):
            assert cut in ("551D", "550T") and key == "1010Y" and physical is None
            assert in_one in ("00", "01", "10", "11")
            return (z == 1) == (in_one[int(m == 240)] == "1")
        if m == 336 and getattr(physical, "q336", None) is not None:
            return physical.admitted(m, r, z)
        if physical is not None and m in (180, 240):
            return physical.admitted(m, r, z)
        if m == 396 and location396 is not None:
            assert location396 in ("N", "P", "I")
            if location396 == "N":
                return z != 1
            return z == 1 and r % 4 == (2 if location396 == "I" else 0)
        if m == 330 and inside330:
            assert not outside330
            return z == 1
        if m == 330 and outside330:
            return z != 1
        if m == 198 and key[4:]:
            return (z == 1) == (key[4:] == "Y")
        if m == 270:
            return j == 2 or (z >= 3 if j == 3 else z == j)
        if m == 486 and cut.endswith("S"):
            return z in (3, 5)
        if m == 108 and large108:
            return z in (0, 1)
        if m == 96 and large96:
            return z in (0, 1)
        if m == 96 and (cut.endswith("B") or outside96):
            return z != 8 - int(cut[0])
        if m == 192 and (cut.endswith("W") or one192):
            return z == 1
        if m == 192 and zero192:
            return z == 0
        if m == 192 and large192:
            return z in (0, 1)
        if m == 192 and cut.endswith("O"):
            return z != 8 - int(cut[0])
        if cut == "LSX" and m in (108, 162):
            return (z < 2) == (m == 108)
        if m == 448 and parity448 is not None:
            assert parity448 in ("L", "S")
            return r % 2 == int(parity448 == "S")
        if m == 352 and parity352 is not None:
            assert parity352 in ("L", "S")
            return r % 2 == int(parity352 == "S")
        if m == 112 and parity112 is not None:
            if parity112 in ("E", "F"):
                assert key[0] == "1"
                return r == 0 if parity112 == "E" else r % 4 == 2
            assert parity112 in ("L", "S")
            return r % 2 == int(parity112 == "S")
        if m == 28:
            return r % 4 == 0
        if m == 40:
            return r % 8 == 2 * ss
        if m == 60:
            return z == 0 and r % 4 == 2 * h
        if m == 100:
            return r % 4 == 2 * pp
        if m == 88:
            return r % 2 == 1
        if m in (30, 150):
            return z == 0
        if m in (42, 66, 126, 210):
            return z == 1
        return True

    def charge(m):
        t = gcd(24, m)
        choices = [
            r for r in range(t) if (m not in even or r % 2 == 0) and admitted(m, r)
        ]
        return max(sum(L[pos, m] for pos in positions(t, r)) for r in choices)

    def rate(j, g):
        t = 8 * 3**j
        return max(sum(R[pos, g] for pos in positions(t, r)) for r in range(t))

    return Q(sum(charge(m) for m in chain(mixed, retained(cut))), S) + sum(
        cost * rate(j, g) for (j, g), cost in tail.items()
    )


def check(
    cut,
    key,
    cert,
    prices,
    B,
    keep70=False,
    omit40=None,
    shared40=False,
    shorten=None,
    boost=False,
    parity112=None,
    outside96=False,
    large96=False,
    large108=False,
    large192=False,
    zero192=False,
    large256=False,
    parity352=None,
    parity448=None,
    extra44=False,
    physical=None,
    location396=None,
    outside330=False,
    inside330=False,
    one192=False,
    in_one=None,
    ninth=None,
    short_row=None,
    tail_grid=False,
):
    X, D, L, R = Counter(), Counter(), Counter(), Counter()
    slopes = {}
    weight, demand = 0, Q()
    for k, v in cert:
        assert all(type(u) == int for u in (k[1:-1] if k[0] == "p" else k[1:]))
        assert type(v) == int and (k[0] == "eq" or v > 0)
        tag, z = k[:2]
        if tag == "eq":
            _, z, j = k
            assert type(j) == type(z) == int and 24 <= j < 96 and z in (0, 1)
            idx = group(z, cells[j])
            assert idx not in slopes
            slopes[idx] = -v * mass(cells[j])
        elif tag == "H":
            _, z, j = k
            assert z in (0, 1, 2, 3, 5) and 0 <= j < len(forms)
            for i, sign in forms[j]:
                X[group(z, i)] += sign * v
        elif tag == "D":
            _, z, h, j, i = k
            assert all(type(u) == int for u in k[1:])
            assert z in (0, 1) and 24 <= j < i < 96
            lo, hi = cells[j], cells[i]
            assert lo[0] == hi[0] and h in arms(hi[0])
            assert all(a <= b for a, b in zip(lo, hi))
            D[group(z, hi), h] += v * mass(hi)
            D[group(z, lo), h] -= v * mass(hi)
        else:
            assert tag == "p"
            pos = z, l, u = tuple(k[1:4])

            req, flag = request(cut, k, key, omit40, shared40, shorten, physical)
            shape, fees = geometry(cut, *pos)
            weight += v
            H = req[-1]
            demand += v * Q(sum(shape[0]), 256 * 243)
            if z == 0 and short_row is not None:
                assert (
                    (cut in ("330D", "550D", "550T") and len(shape[0]) == 80)
                    or (
                        cut in ("331D", "553D", "335D")
                        and len(shape[0]) == 81
                        and short_row == "H1"
                    )
                ) and parity112 == "E"
                assert not extra44 and ninth is physical is omit40 is shorten is None
                assert (key, short_row) in {
                    ("1010Y", "H0"),
                    ("1102", "H1"),
                    ("1110Y", "H1"),
                    ("1110Y", "Q1"),
                    ("1110Y", "Q3"),
                }
                gain = 0
                if short_row == "H0" and (l, u) == (2, 0):
                    gain = 80 * 8
                if short_row == "H1" and (l, u) in ((2, 1), (3, 1)):
                    gain = 40 * 71
                if short_row == "Q1" and inside(1, l, u):
                    gain = 112 * 8
                if short_row == "Q3" and inside(3, l, u):
                    gain = 80 * 8
                demand += v * Q(gain, 24 * 81 * (1000 - req[1][0]))
            if z == 0 and ninth is not None:
                assert key == "1010Y" and len(shape[0]) == 81 and parity112 == "E"
                assert ninth in (0, 1) and physical is omit40 is shorten is None
                if (l, u) == (2, ninth) or (ninth == 1 and (l, u) == (3, 1)):
                    demand += v * Q(
                        80 if ninth == 0 else 40, 24 * 9 * (1000 - req[1][0])
                    )
            if z < 2:
                w, pure = weights(
                    z,
                    l,
                    u,
                    key[:4],
                    req[1],
                    len(shape[0]),
                    keep70,
                    omit40,
                    shorten,
                    boost,
                    align112=parity112 == "E",
                    physical=physical,
                )
                if physical is not None:
                    assert keep70 and boost and not extra44
                    _, excess = physical.loss(z, l, u, req[1][0], len(shape[0]))
                    demand += v * Q(sum(shape[0]), 256 * 243) * excess
            if (
                not shorten
                and physical is None
                and omit40 != 0
                and key[3] == "0"
                and key[0] == key[1]
                and z == 0
                and inside(int(key[0]), l, u)
            ):
                excess = 48 + 40 * (key[0] == key[2])
                if extra44 and key[:4] == "1110" and l < 3:
                    assert (
                        len(shape[0]) == 81
                        and keep70
                        and omit40 is None
                        and not shared40
                    )
                    excess *= 2
                demand += v * Q(
                    excess * (len(shape[0]) - 72), 24 * 81 * (1000 - req[1][0])
                )
            for m, cost in fees.items():
                a = min(4, (m & -m).bit_length() - 1)
                factor = pure[a, m % 9 != 0] if z < 2 else 1 - H[0][0]
                L[pos, m] += v * cost * factor
            for n, cost in prices[req, flag].items():
                if z == 0 and n == shorten:
                    continue
                if z == omit40 and n == 40:
                    continue
                if (
                    shared40
                    and z < 2
                    and l == 3
                    and u == int(key[0])
                    and n in (70, 210)
                ):
                    assert not flag
                    continue
                if z == 0 and n == 70 and not keep70:
                    continue
                L[pos, n] += v * cost
            gamma = [Q(1000, 1000 - a) for a in req[1]]
            for g in {g for _, g in tail}:
                R[pos, g] += (
                    v
                    * (1 - H[0][3] if g % 5 else 1)
                    * prod(y for p, y in zip(P, gamma) if not g % p)
                )
            shape_bound = (
                refined_profile if z >= 3 and cut[0] in "35" else high_profile
            )(shape)
            for i in cells:
                t = H[int(i[1] == 1)][i[0] - 1]
                r = prod(
                    y if bit else (p - y - (5 * t if p == 5 else 0)) / (p - 1)
                    for p, y, bit in zip(P, gamma, i[2:])
                )
                if z < 2:
                    r = w[i[0], i[2:], i[1] == 1]
                assert r >= 0
                a = v * mass(i) * r * shape_bound[i[:2]]
                if l == 1:
                    X[group(z, i)] += a
                elif a:
                    assert i[0] >= l
                    X[group(z, base(i, a=1))] += a
                    for depth in range(2, i[0] + 1):
                        cell = group(z, base(i, a=depth))
                        for h, digits in arms(depth).items():
                            if any(inside(q, l, u) for q in digits):
                                D[cell, h] += a
    # For each cell the nonnegative increments sum to X_i-X_{i-24}.
    # For ternary rank zero group() has already identified both regions.
    for z, i in {cell for cell, h in D} | set(slopes):
        slope = max(D[(z, i), h] for h in arms(i[0]))
        # A larger coefficient is also valid because the sum is nonnegative.
        if (z, i) in slopes:
            slope = max(slope, slopes[z, i])
        X[z, i] += slope
        X[z, base(i, a=i[0] - 1)] -= slope
    gap = (
        demand
        - low(
            cut,
            key,
            L,
            R,
            parity112,
            outside96,
            large96,
            large108,
            large192,
            zero192,
            large256,
            parity352,
            parity448,
            physical,
            location396,
            outside330,
            inside330,
            one192,
            in_one,
        )
        - sum(high_total(X, *B))
    )
    if tail_grid:
        from tail355.prices import saving

        gap += saving(cut, R, geometry, positions)
    assert weight > 0 and gap > 0, (key, gap)
    return gap * 10**15 // weight


def run():
    note, update = map(Path, sys.argv[1:3])
    workers = int(sys.argv[3])
    tables(note)
    B = revised(note, update)
    records = [(*f.stem.split("-"), json.load(gzip.open(f))) for f in files(here)]
    jobs = sorted(
        {
            request(cut, k, key)
            for cut, key, cert in records
            for k, v in cert
            if k[0] == "p"
        }
    )
    print(
        "files",
        len(records),
        "jobs",
        len(jobs),
        "shared-digit jobs",
        sum(flag for req, flag in jobs),
        flush=True,
    )
    with ProcessPoolExecutor(max_workers=workers) as pool:
        prices = dict(zip(jobs, pool.map(compute_price, jobs, chunksize=4)))
    margins = []
    for cut, key, cert in records:
        gap = check(cut, key, cert, prices, B)
        print(cut + "-" + key, gap, flush=True)
        margins.append(gap)
    print("minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
