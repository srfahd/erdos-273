"""Enumerate the consequences of the cited digit restrictions only."""
from collections import Counter
from itertools import permutations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


def enumerate_digits():
    patterns = Counter()
    no_one = Counter()
    digits = range(5)
    for a, b, w, f, u in permutations(digits):
        # a, b are the digits of 10 and 30. The even A witness
        # distinguishes these and the digits w, f of 60 and 150.
        symbol = {w:"W", f:"F", u:"U"}
        for g, x, y in product(digits, repeat=3):
            if g in (a, b, w, x):  # left60W
                continue
            if x in (a, b) or y in (a, b, x):  # spot40, close111, cross40W
                continue
            for mask in range(16):
                if bin(mask).count("1") < 3:  # closeCross
                    continue
                if mask & 2:
                    if x == f:  # quarter 1 cannot witness on this digit
                        continue
                elif y == g:  # missing quarter 1 implies 023-0123, end100W
                    continue
                key = "".join(symbol[v] for v in (g, x, y))
                patterns[key] += 1
                if not mask & 2:
                    no_one[key] += 1
    return patterns, no_one


if __name__ == "__main__":
    patterns, no_one = enumerate_digits()
    expected = {"FWF", "FWU", "FUF", "FUW", "UWU", "UWF", "UFW"}
    assert set(patterns) == expected
    assert set(no_one) == {"FWU", "FUW", "UWF", "UFW"}
    assert all(n == 120 for n in no_one.values())
    assert all(patterns[k] == no_one[k] + 480 * (k[1] != "F") for k in expected)
    print("G 40 100 | quarter 1 present | quarter 1 absent")
    for k in sorted(patterns):
        print(*k, "|", patterns[k] - no_one[k], "|", no_one[k])
    print("PASS")
