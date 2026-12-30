"""Transport every physical position to the representative used by the verifier."""
from collections import Counter
import gzip
from itertools import product
import json

if __package__:
    from . import cases, check
else:
    import cases, check

if not __debug__:
    raise RuntimeError("Enable assertions")


def run():
    with gzip.open(check.here / "weights.gz") as stream:
        _, weights = json.load(stream)
    codes = {tag: check.code_for(tag) for tag in check.tags}
    assert set(codes) == set(weights) == cases.enumerate_cases()["closeCross"]
    check.install()
    seen = Counter()
    tested = 0
    addresses = product(range(2), (0, 2), (1, 3), (0, 2), ((0, 0), (1, 0), (1, 1)),
                        range(4), range(3), range(9))
    for eta, even, odd, i, (v, h), r, d, k in addresses:
        # Send the even quarter of A to 0, acting on 280 and 88 as well.
        binary = [t ^ 2 if even == 2 and t % 2 == 0 else t for t in range(16)]
        # Keep 126 in third zero. Name the third of 198 as 0 or 1, and
        # rotate the last digit within the third of 378 to put it first.
        thirds = (0, 2, 1) if d == 2 else (0, 1, 2)
        ternary = [thirds[j % 3] + 3 * ((j // 3 - (k // 3) * (j % 3 == k % 3)) % 3)
                   for j in range(9)]
        assert sorted(binary) == list(range(16)) and binary[even] == 0
        assert sorted(ternary) == list(range(9)) and ternary[k] <= 2
        split = eta == 1 and odd == 3 and (v, h, r) == (0, 0, 3)
        tag = f"1{eta}1-0{odd}-{binary[i]}-{v}{h}-{binary[r]}-{thirds[d] if split else 3}"
        code = codes[tag]
        seen[tag] += 1
        assert code[7:10] == (1, eta, 1) and code[-2:] == ((0, odd), (0, 1, 2, 3))

        for z, t, j in product((0, 1), range(16), range(9)):
            # Count on the original cell, then compare on its image.
            a = (208 + 200 * (z == 0) + 40 * (t % 2) + 200 * (t % 4 == 1)
                 + 200 * (z == 0 and t % 2 == eta) + 40 * (z == 0 and t % 4 in (even, odd))
                 + 200 * (z == 0 and j == 0))
            b = int(t % 2 == 0) + z * (1 + (j % 3 == 0) + (j == k))
            c = 1 + z + int(t % 4 == r) + z * int(split and j % 3 == d)
            n = 1 + z + int(t % 4 == i) + int(z == v and t % 2 == h)
            observed = check.six.positions(z, binary[t], ternary[j] if z else j,
                                           ternary[k] if z else 9, code[7:])
            assert observed == (a, b, c, min(n, 6 - b))
            tested += 1

    assert set(seen) == set(codes)
    assert Counter(seen.values()) == {54: 94, 18: 2, 36: 2}
    print("placements", sum(seen.values()), "representatives", len(seen))
    for size, count in sorted(Counter(seen.values()).items()):
        print("preimages", size, "representatives", count)
    print("physical comparisons", tested)
    print("PASS")


if __name__ == "__main__":
    run()
