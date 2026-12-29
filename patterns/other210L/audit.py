"""Audit all six-coordinate geometry assignments, binary tests and destinations."""

from collections import Counter
from itertools import product
from fractions import Fraction as Q
from functools import cache
from math import gcd
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from columns1100.confirm import domain
from loss0100.confirm import key

regions = (0, 1, 3, 5)
outside0 = {"333T", "333D", "555D", "335T"}
outside1 = outside0 | {"553T", "330", "550"}


def geometry(case):
    a, b, c, u, v, p = case
    if b < 2:
        return str(b) + (str(c) if c < 2 else "S")
    if a < 2:
        return "LSX"
    if a != b:
        return f"{a}{b}X"
    head = f"{a}{b}{c}"
    if c == 0:
        return head
    if u != 8 - a:
        return head + "B"
    if v != 8 - a:
        return head + "O"
    return head + ("D" if p == 0 else "T")


def shapes(case):
    a, b, c, u, v, p = case
    rows = {0: [128] * 81, 1: [128] * 81, 3: [48] * 27 + [16] * 27, 5: [48] * 54}
    dropped = set()
    # Row deletions. The first large digit on 162 takes priority.
    if b < 2:
        del rows[b][:3]
        dropped.add(162)
        if c < 2:
            del rows[c][:1]
            dropped.add(486)
    elif a >= 3:
        del rows[a][:9]
        del rows[b][:3]
        dropped.update((108, 162))
        if a == b:
            del rows[c][:1]
            dropped.add(486)
    # Column deletions only arise in the equal small-region branch with c != 0.
    if a == b and a >= 3 and c and u == 8 - a:
        dropped.add(96)
        lost = 8
        if v == u:
            dropped.add(192)
            lost += 4
            if p == 3:
                dropped.add(256)
                for z in (3, 5):
                    rows[z] = [w - 1 for w in rows[z]]
        rows[u] = [w - lost for w in rows[u]]
    return {z: (tuple(widths), 5) for z, widths in rows.items()}, dropped


def geometries():
    counts = Counter()
    domains = {}
    lost = {}
    pure = set(domain("LSX")[0][1])
    assert len(pure) == 33
    for case in product(*(regions,) * 5, (0, 3)):
        cut = geometry(case)
        expected = key(*case)
        if expected is None:
            expected = 3 * str(case[0]) + ("T" if case[-1] else "D")
        assert cut == expected
        counts[cut] += 1
        shapes0, dropped = shapes(case)
        if cut not in domains:
            domains[cut] = domain(cut)
        for z, (shape, fees) in domains[cut].items():
            assert shape == shapes0[z], (
                case,
                cut,
                z,
                Counter(shape[0]),
                Counter(shapes0[z][0]),
            )
            assert set(fees) == pure - dropped
        lost[cut] = tuple(81 - len(shapes0[z][0]) for z in (0, 1))
    assert len(counts) == 35 and sum(counts.values()) == 2048
    return counts, lost, domains


def assignments():
    counts, lost, domains = geometries()
    directions = Counter()
    for r, a, b, c, d in product(range(2), range(2), range(4), range(2), range(2)):
        side = (b - a) % 2
        shift = (side - b) % 4
        assert (a + shift) % 2 == 0 and (b + shift) % 4 == side
        directions[r, f"{side}{(c+shift)%2}{(d+shift)%2}"] += 1
    assert len(directions) == 16 and set(directions.values()) == {4}
    dest = Counter()
    skip = Counter()
    for cut, count in sorted(counts.items()):
        for (r, shp), number in directions.items():
            n = count * number
            if cut == "555T":
                skip["555T"] += n
            elif shp == "111" and cut in (outside1 if r else outside0):
                skip[f"111-R{r}"] += n
            else:
                branch = "0" if shp == "111" and cut in outside1 else "J"
                assert branch != "0" or r == 0
                dest[f"{cut}-{branch}{shp}"] += n
    assert sum(dest.values()) + sum(skip.values()) == 2048 * 64
    return counts, lost, domains, dest, skip


# start additional audit

sys.path.insert(0, str(here))
import check

n = check.n
bits = tuple(product(range(2), repeat=3))


def addresses(tag, cut, code):
    region, s, h, p = map(int, tag)

    def accept(m, x):
        if m in (30, 150, 210):
            return x % 6 == 0
        if m in (42, 66, 126, 198, 330, 378, 396, 462):
            return x % 6 == 4
        if m == 270:
            return x % 6 == 0 if region == 0 else x % 6 in (0, 4)
        if m == 420:
            return x % 6 in (0, 4)
        if m == 28:
            return x % 4 == 0
        if m == 40:
            return x % 8 == 2 * s
        if m == 60:
            return x % 6 == 4 and x % 4 == 2 * h
        if m == 100:
            return x % 4 == 2 * p
        if m in (10, 22, 70, 88, 250):
            return x % 2 == 0
        z = x % 3 + 3 * (x % 2)
        if cut == "LSX":
            if m == 108:
                return z in (0, 1)
            if m == 162:
                return z in (3, 5)
        if m == 486 and cut.endswith("S"):
            return z in (3, 5)
        if m == 96 and cut.endswith("B") or m == 192 and cut.endswith("O"):
            return z in (0, 1, int(cut[0]))
        if m == 256 and cut.endswith("D"):
            return x % 2 == 0
        return True

    labels = set(n.core.mixed) | set(n.core.domain(cut)[0][1])
    assert {112, 270, 378, 396, 420} <= labels
    for m in labels:
        g = gcd(m, 144)
        expected = {x % g for x in range(144) if accept(m, x)}
        actual = {r for r in range(g) if n.core.allowed(m, r, code, None, cut)}
        assert actual == expected and actual, (m, cut, tag, actual, expected)
    return len(labels)


def ternary():
    # Independently enumerate the third of 126, ninth of 378 and ninth of 270.
    # In region 1 the width of 270 is unused, so its address remains free.
    counts = Counter()
    for z, a, b, c in product(range(2), range(3), range(9), range(9)):
        k = (b - a) % 3
        shift = (k - b) % 9
        assert (a + shift) % 3 == 0 and (b + shift) % 9 == k
        assert sorted((j + shift) % 9 for j in range(9)) == list(range(9))
        # The ninth in region 0 can be shifted separately.
        counts[z, k, (c + shift) % 9 if z else 0] += 1
    assert sum(counts.values()) == 486 and len(counts) == 30
    return counts


@cache
def outside(z, q, s, h):
    # Rename the digits of 10 and G to 0 and 1. Each of 30, 40, 60 differs
    # from both, but the three remaining digits can coincide.
    possible = set()
    for a30, a40, a60 in product((2, 3, 4), repeat=3):
        banned = {0, 1}
        if z == 0:
            banned.add(a30)
        if q % 4 == s:
            banned.add(a40)
        if z == 1 and q % 2 == h:
            banned.add(a60)
        possible.add(5 - len(banned))
    return max(possible)


@cache
def lengths(tag, z, q, j, k):
    region, s, h, p = map(int, tag)
    fives = {10, 250}
    sevens = set()
    elevens = {22}
    if q in (0, 2, 4, 6):
        sevens.add(28)
    if q % 2 == p:
        fives.add(100)
    if q % 4 == s:
        fives.add(40)
    if z == 0:
        fives.update((30, 150))
        if not region and not j:
            fives.add(270)
    else:
        if q % 2 == h:
            fives.add(60)
        sevens.add(42)
        elevens.add(66)
        if j in (0, 3, 6):
            sevens.add(126)
        if j == k:
            sevens.add(378)
    return sum(1000 // gcd(m, 125) for m in fives), len(sevens), len(elevens)


@cache
def integrate(z, L, b, c, other, caps):
    g, h, k = (Q(1000, 1000 - d) for d in caps)
    u, v, w = g / 5, h / 7, k / 11
    full = max(u, min(Q(1), g * (1 - Q(L, 1000))))
    R = lambda a: min(Q(1), h * (1 - Q(b + a, 7)))
    T = lambda a: min(Q(1), k * (1 - Q(c + a, 11)))
    V = R(0)
    W = T(0)
    Y = R(2 - z)
    M = min(full, other * u)
    assert 0 < u <= M <= full and 0 < v <= Y <= V and 0 < w <= W
    # Integrate the available 7 widths over all 5 and then off G.
    inside = (full - u) * (Y - v) + (M - u) * (V - Y)
    pure = (full * Y + M * (V - Y)) * W
    loss = (full - u) * (V - v) - inside

    def high(mask):
        widths = [
            Q(1) if flag or t == 1 else (x - t) / (1 - t)
            for flag, t, x in zip(mask, (u, v, w), (full, V, W))
        ]
        pair = widths[0] * widths[1]
        if mask[:2] == (0, 0) and u < 1 and v < 1:
            pair = inside / ((1 - u) * (1 - v))
        return pair * widths[2]

    # Spend the spare capacity on the shorter of the two targets first.
    spare = max(Q(), g * (Q(caps[0] - L, 1000)))
    targets = []
    for _ in range(2 - z):
        amount = min(4 * u / 5, spare)
        targets.append(u - amount)
        spare -= amount
    credit = last = Q()
    for end in sorted(set(targets + [u, full])):
        x = 1 - R(sum(t >= end for t in targets))
        y = 1 - T(int(z and end <= u))
        credit += (end - last) * ((1 - W) * x + (1 - V) * y - (1 - V) * (1 - W))
        last = end
    return (1 - full, 1 - V, 1 - W, loss, credit), pure, tuple(map(high, bits))


def band(values, a):
    width = 2 ** (4 - a)
    return sum(values[width // 2 : width], Q()) / max(1, width // 2)


def compute(tag, z, level, u, caps, lost):
    code = (1, 0, 1, 1, 0, 0, 0, 4, 8, 3, 2, 3)
    _, s, h, _ = map(int, tag)
    columns = [q for q in range(8) if q % 2 ** (level - 1) == u]
    W, F = Counter(), Counter()
    credits = []
    for k in range(9) if z else (0,):
        cells = []
        for j in range(9):
            row = []
            for q in columns:
                L, b, c = lengths(tag, z, q, j, k)
                assert n.widths(z, q, j, (*code[7:], k)) == (L, b, c)
                other = outside(z, q, s, h)
                assert n.outside_digits(z, q) == other
                point = integrate(z, L, b, c, other, caps)
                if k < 3:
                    assert point[0] == n.physical(z, q, j, caps, (*code[7:], k))
                row.append(point)
            cells.append(row)
        # Give each ninth nine rows then drop the lost rows in the worst position.
        cr = sorted(sum(x[0][4] for x in row) for row in cells for _ in range(9))
        credits.append(sum(cr[: 81 - lost]) / 3888)
        if k >= 3:
            assert credits[k] == credits[k % 3]
            continue
        H = []
        for a in range(1, 5):
            ordered = sorted(band(sorted(x[0][0] for x in row), a) for row in cells)
            values = sorted(ordered * 9)
            assert values[0] == values[26]
            H.append((values[0], sum(values[27 : 81 - lost]) / (54 - lost)))
            limit = 2 ** (4 - max(level, a))
            pure = [sum(sorted(x[1] for x in row)[-limit:]) / limit for row in cells]
            F[a, False] = max(F[a, False], max(pure))
            F[a, True] = max(F[a, True], sum(sorted(pure * 9)[lost:]) / (81 - lost))
        for i, mask in enumerate(bits):
            for a in range(level, 5):
                ordered = sorted(
                    band(sorted((x[2][i] for x in row), reverse=True), a)
                    for row in cells
                )
                W[mask, a, False] = max(W[mask, a, False], max(ordered))
                W[mask, a, True] = max(
                    W[mask, a, True], sum(sorted(ordered * 9)[lost:54]) / (54 - lost)
                )
    return tuple(zip(*H)), dict(W), dict(F), min(credits)


def reports(mode):
    rows = (here / (mode + ".txt")).read_text().splitlines()
    assert rows[0] == "case tests base credit total"
    result = {}
    for line in rows[1:]:
        tag, count, base, credit, total = line.split()
        assert tag not in result
        assert int(base) + int(credit) == int(total) > 0 and int(credit) >= 0
        result[tag] = (int(count), int(credit), int(total))
    return result


def main():
    counts, lost, domains, dest, skip = assignments()
    triples = ternary()
    assert set(dest) == {p.stem for p in here.glob("*.gz")}
    assert (
        set(dest) == set(check.manifest())
        and len(list(check.manifest())) == len(dest) == 268
    )
    print("counts", sorted(counts.items()))
    print(
        "assignments",
        sum(counts.values()),
        "directions",
        sum(dest.values()),
        "remaining",
        sorted(skip.items()),
    )
    print("files", len(dest), "ternary", sum(triples.values()))
    print("lost", sorted(Counter(lost.values()).items()))
    records = Counter()
    diffs = []
    expected = {}
    labels = 0
    checks = {}
    for name in sorted(dest):
        cut, label = name.split("-")
        tag = label.replace("J", "2")
        code, envelope = check.configure(label, cut)
        assert code == (1, 0, 1, 1, 0, *lost[cut], 4, 8, 3, 2, 3)
        labels += addresses(tag, cut, code)
        cert = json.load(gzip.open(here / (name + ".gz")))
        rec = Counter(k[0] for k, v in cert)
        records.update(rec)
        rates = Counter()
        weight = 0
        for key, v in cert:
            if key[0] != "p":
                continue
            _, z, l, u, d, e, f, order = key
            assert check.core.request(key, code, cut)[1] == 0
            weight += v
            if z < 2:
                rates[z, l, u, (d, e, f)] += v
        records["rectangles"] += len(rates)
        value = Q()
        for test, v in rates.items():
            z = test[0]
            args = tag, *test, lost[cut][z]
            if args not in expected:
                expected[args] = compute(*args)
            assert expected[args] == envelope(*test, code)
            value += v * expected[args][3]
        checks[name] = rec["p"], value * 10**15 // weight
    print("records", sorted(records.items()))
    print(
        "labels",
        labels,
        "rectangles",
        len(expected),
        "physical types",
        integrate.cache_info().currsize,
    )
    fast, signed = map(reports, ("fast", "signed"))
    assert set(fast) == set(signed) == set(dest)
    for name in sorted(dest):
        assert fast[name][:2] == signed[name][:2] == checks[name]
        diffs.append(signed[name][2] - fast[name][2])
    assert min(diffs) >= 0 and max(diffs) <= 8
    print(
        "minimum",
        min(row[2] for row in fast.values()),
        min(row[2] for row in signed.values()),
    )
    print("difference", min(diffs), max(diffs))
    print("PASS")


if __name__ == "__main__":
    main()
