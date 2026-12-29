"""Physical profiles for 553 and 555 in the first case of 333D."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

if __package__:
    from .profiles import frames, bounds, caps, canonical, flatten, clipped
else:
    from profiles import frames, bounds, caps, canonical, flatten, clipped


def block(k, d):
    return set(range(k * d, k * d + d))


@lru_cache(None)
def three():
    """All allowed ternary trees in R3, classified by the block of 1296."""
    result = defaultdict(set)
    # First the 27 wide rows, then the 27 narrow rows.
    for p, q, r in product(range(3), range(9), range(3, 6)):
        A, B, E = block(p, 9), block(q, 3), block(r, 9)
        if A & B:
            continue
        for c in set(range(54)) - (A | B | E):
            # The entire row of 486 must have a private point.
            dead = A | B | E | {c}
            w = tuple(0 if i in dead else (48 if i < 27 else 16) for i in range(54))
            result["-"].add(canonical(w))
            for h in range(18):
                H = block(h, 3)
                if H & (A | B | E):
                    continue  # 1296 would be redundant.
                if h >= 9 and c in H:
                    continue  # 486 would be redundant.
                out = list(w)
                for t in H - {c}:
                    out[t] -= 16
                assert min(out) >= 0 and sum(w) > sum(out)
                result["w" if h < 9 else "n"].add(canonical(out))
    return dict(result)


def masks(d):
    return tuple(
        sum(1 << k for k in range(t, 256, d)) for t in range(d) if t % 16 in (6, 10, 14)
    )


@lru_cache(None)
def counts():
    """Enumerate R5 columns, retaining both block widths and the cut by 1296."""
    U = sum(masks(16))
    # Fix 96 by permuting the three binary residues and their two lifts.
    C = masks(32)[0]
    D, F, P, J, K = map(masks, (64, 64, 256, 128, 16))
    # C,d,f,p,j,k represent 96,192,576,768,1152,1296 respectively.
    assert tuple(len(xs) for xs in (D, F, P, J, K)) == (12, 12, 48, 24, 3)
    result = defaultdict(Counter)
    for d, f in product(D, F):
        if C & d or (C | d) & f:
            continue
        # The block of 576 has index zero.
        base = U ^ (C | d)
        old = (base ^ f, base)
        for t in (0, 1):
            # t is the block of 1152. Private points rule out inclusion.
            js = [j for j in J if j & old[t] == j]
            ps = [p for p in P if p & base]
            for j, p in product(js, ps):
                left = (old[0] & ~j, old[1]) if t == 0 else (old[0], old[1] & ~j)
                freeP = 27 * sum(bool(c & p) for c in left)
                if not freeP:
                    continue
                freeJ = 27 * (j & ~p).bit_count()
                assert freeJ > 0
                freeF = 27 * (f & ~p).bit_count()
                assert freeF >= 73
                residual = tuple(c & ~p for c in left)
                a, b = (c.bit_count() for c in residual)
                result[t, "-"][a, b, 0] += 1
                for h, k in product(range(2), K):
                    # At 1296, mark three rows of block h. Count surviving
                    # columns after all other classes of the enumeration.
                    size = (residual[h] & k).bit_count()
                    if not size:
                        continue
                    if freeF - (0 if h else 3 * (f & ~p & k).bit_count()) < 73:
                        continue
                    if freeJ - (3 * (j & ~p & k).bit_count() if h == t else 0) <= 0:
                        continue
                    if freeP - 3 * (left[h] & p & k).bit_count() <= 0:
                        continue
                    result[t, str(h)][a, b, size] += 1
    return dict(result)


@lru_cache(None)
def five():
    result = {}
    for (t, h), data in counts().items():
        trees = set()
        for a, b, n in data:
            w = [a] * 27 + [b] * 27
            if h != "-":
                # All unmarked rows of a block have the same columns.
                for i in block(9 * int(h), 3):
                    w[i] -= n
            assert min(w) >= 0
            trees.add(canonical(w))
        result[t, h] = trees
    return result


@lru_cache(None)
def combined():
    """Map (triple, block of 1152, block of 1296) to (R3 trees, R5 trees)."""
    frames()
    r, s = three(), five()
    result = {}
    for t in (0, 1):
        for h in ("w", "n"):
            result["553", t, h] = r[h], s[t, "-"]
        for h in ("0", "1"):
            result["555", t, h] = r["-"], s[t, h]
    assert len(result) == 8
    for (key, t, h), (A, B) in result.items():
        w3, _ = bounds(A)
        w5, _ = bounds(B)
        assert sum(w3) == 960 - 48 * (key == "553")
        assert sum(w5) == 1728 - 48 * (key == "555")
        assert sum(w3) + sum(w5) == 2640
    return result


def run():
    print("capacities", *caps)
    for key, trees in sorted(combined().items()):
        print(*key)
        for z, records in zip((3, 5), trees):
            w, lim = bounds(records)
            form = " ".join(f"{n}x{v}" for v, n in Counter(w).items())
            print(" region", z, "trees", len(records), "area", sum(w), "rows", form)
            for b in range(2, 6):
                old = tuple(clipped(w[: 243 // 3**b], c) for c in caps)
                if lim[b] != old:
                    print("  depth", b, *lim[b])
    print("PASS")


if __name__ == "__main__":
    run()
