"""Check both partitions at 5, omitting 250, 400 and 750 from overlap counts."""

from collections import Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def overlap(digits, children):
    occupied = {c for c in children if c % 5 not in digits}
    return 5 * (len(digits) - len(set(digits))) + len(children) - len(occupied)


def run():
    # 10, 30 and G are 0, 1 and 2. Allow 60 to repeat 10 or 30.
    g = 2
    counts = Counter()
    for f, h, c, b, x, y in product(
        (3, 4),
        (0, 1, 3, 4),
        [i for i in range(25) if i % 5 != g],
        range(25),
        range(5),
        range(5),
    ):
        t0 = overlap((0, 1, h, x), (b,))
        t1 = overlap((0, 1, f, x), (b, c))
        y0 = overlap((0, 1, h, y), (b,))
        y1 = overlap((0, 1, f, y), (b, c))

        if t0:
            counts["001", "T0"] += 1
        elif b % 5 == g:
            assert y1
            counts["001", "GFY1"] += 1
        else:
            assert x == g
            counts["001", "GT"] += 1

        if x == y == g:
            counts["011 basic", "remaining"] += 1
            counts["011 refined", "remaining"] += 1
            continue
        if t1:
            counts["011 basic", "T1"] += 1
        else:
            assert y0 and y1
            counts["011 basic", "Y1Y0"] += 1

        if y == g:
            assert t1
            counts["011 refined", "T1GY"] += 1
        elif b % 5 == g:
            assert t1 and y1
            counts["011 refined", "T1GFY1"] += 1
        elif t1:
            assert y0 and y1
            counts["011 refined", "T1Y0Y1"] += 1
        else:
            assert x == g and y0 and y1 >= 2
            counts["011 refined", "GTY1Y1Y0"] += 1

    for code in ("001", "011 basic", "011 refined"):
        assert sum(v for (k, m), v in counts.items() if k == code) == 100000
    for (code, method), n in sorted(counts.items()):
        print(code, method, n)
    print("PASS")


if __name__ == "__main__":
    run()
