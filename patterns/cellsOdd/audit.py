"""Finite witness restrictions with two different marked rows."""

from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def overlap():
    # The common period of 70, 210, 280 and 420 is 840.
    total = 0
    for a in range(1, 280, 2):
        points = set(range(a, 840, 280))
        for z in (3, 5):
            for d in range(z, 210, 6):
                if (d-a)%70:
                    continue
                here = {x for x in points if x%6 == z}
                assert len(here) == 1
                assert here == points & set(range(d, 840, 210))
                for f in (d, d+210):
                    if (a-f)%4:
                        continue
                    assert here == {x for x in range(f, 840, 420) if x%8 == a%8}
                    total += 1
    print("coincident traces", total)


def rows():
    for h in (0, 1):
        possible = [0]*4
        # Name the rows of 10 and 30 by 0 and 1.
        for q, x, y, a, d in product(range(4), *(range(5),)*4):
            single = [0, 1]+[x]*(q == 1)+[y]*(q%2 == h)
            if len(set(single)) < len(single) or {a,d}.intersection(single):
                continue
            if h == q == 1:
                assert a == d
            if a == d:
                continue
            possible[q] += 1
            if q == 1:
                assert h == 0 and len({0, 1, x, a, d}) == 5
            if q%2 == h:
                assert len({0, 1, y, a, d}) == 5
        assert [i for i,n in enumerate(possible) if not n] == ([1] if h else [])
        print(f"1{h}1", "distinct rows by quarter", *possible)


def pairs():
    n = 0
    for counts in product(range(8), repeat=5):
        used = sum(counts)
        cost = used + min((counts[i] == 0) + (counts[j] == 0)
                          for i in range(5) for j in range(i))
        for k in range(max(3, used), max(4, used+3)):
            possible = cost <= k-1
            assert possible == (used <= k-2 or
                               used == k-1 and max(counts) != used)
            n += 1
    print("distinct-row capacities", n)


if __name__ == "__main__":
    overlap()
    rows()
    pairs()
    print("PASS")
