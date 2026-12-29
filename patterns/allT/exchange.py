"""Finite residue checks for the exchanges at 112, 198 and 270."""

from itertools import product
from math import gcd, isqrt, lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def allowed(m):
    if m == 112:
        yield set(range(1, m, 2))
        for half in (1, 3):
            yield set(range(half, m, 4))
    else:
        if m == 270:
            yield {a for a in range(m) if a % 6 in (3, 5)}
        for region in (3, 5):
            yield set(range(region, m, 6))


def geometry(m, r, c, fine):
    period = m * r * c
    assert gcd(r, c) == 1 and period == lcm(m * r, m * c)
    assert lcm(m, fine) == m * c
    assert lcm(m, 6 if m == 112 else 4) == m * r
    assert all(prime(n + 1) for n in (m, m * r, m * c))
    domains = list(allowed(m))
    originals = destinations = 0
    for permitted in domains:
        for a in permitted:
            old = set(range(a, period, m))
            active = {x for x in old if x % 6 != 1}
            rows = {x % (6 if m == 112 else 4) for x in active}
            assert rows == ({3, 5} if m == 112 else {1, 3})
            assert len({x % fine for x in active}) == c
            assert len({(x % (m * r), x % (m * c)) for x in active}) == len(active) == 2 * c
            for x, y in product(active, repeat=2):
                assert ((x - y) % (m * c) == 0) == ((x - y) % fine == 0)
                assert ((x - y) % (m * r) == 0) == (
                    (x - y) % (6 if m == 112 else 4) == 0
                )
            originals += 1
        for b in set(range(m)) - permitted:
            target = set(range(b, period, m))
            for d in (r, c):
                for lift in range(b, m * d, m):
                    former = set(range(lift, period, m * d))
                    assert former <= target
                    assert not {x % m for x in former} & permitted
            destinations += 1
    return originals, destinations


def supports(m, r, c):
    # Every active grid has exactly two rows and c columns.
    period = m * r * c
    active = {x for x in range(3, period, m) if x % 6 != 1}
    rows = [{x for x in active if x % (m * r) == a} for a in range(3, m * r, m)]
    cols = [{x for x in active if x % (m * c) == b} for b in range(3, m * c, m)]
    assert sum(bool(row) for row in rows) == 2 and len(active) == 2 * c
    minimum = len(active)
    total = retained = 0
    for bits in product(range(2), repeat=len(active)):
        total += 1
        points = {p for p, bit in zip(sorted(active), bits) if bit}
        row_count = len({x % (m * r) for x in points})
        col_count = len({x % (m * c) for x in points})
        assert any(points <= row for row in rows) == (row_count <= 1)
        assert any(points <= col for col in cols) == (col_count <= 1)
        possible = any(points <= row | col for row, col in product(rows, cols))
        assert possible == any(len(row & points) <= 1 for row in rows if row)
        if not possible:
            minimum = min(minimum, len(points))
            retained += 1
    assert minimum == 4 and retained == (2**c - 1 - c) ** 2
    return total, retained, minimum


def exchange336():
    count = 0
    for half, region1 in product((1, 3), (3, 5)):
        for a, b in product(range(half, 112, 4), range(half, 336, 4)):
            if b % 6 != region1 or b % 112 == a:
                continue
            old = set(range(a, 336, 112))
            new = set(range(b % 112, 336, 112))
            assert old.isdisjoint(new) and b in new
            (lift,) = (x for x in old if x % 6 == 8 - region1)
            assert lift % 4 == half and lift % 6 != region1
            count += 1
    assert count == 3024
    return count


def run():
    print("m originals forbidden supports retained minimum")
    for args in ((112, 3, 4, 64), (198, 2, 5, 5), (270, 2, 3, 81)):
        print(args[0], *geometry(*args), *supports(*args[:3]))
    print("exchanges at 336", exchange336())
    print("PASS")


if __name__ == "__main__":
    run()
