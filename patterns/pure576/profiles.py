"""Physical rows and ternary support bounds in the two D assignments."""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

wide = (6, 10, 14)
narrow = (10,)
kinds = {3: (wide, narrow), 5: (wide, wide)}
pairs = {10: (6, 22, 30, 70), 22: (6, 30, 46, 70), 34: (6, 22, 30, 46)}
caps = (128, 64, 32, 16, 8, 4, 2, 1)


def frames():
    for a, B in pairs.items():
        for b in B:
            frame = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
            U = {
                i for i in range(0, 144, 2) if all(i % m != r for m, r in frame.items())
            }
            assert {i % 6 for i in U} == {0, 4}
            for z in (3, 5):
                h = 4 if (z == 5) == (b in (6, 30)) else 0
                rows = [
                    tuple(sorted(i % 16 for i in U if i % 9 == r))
                    for r in range(h % 3, 9, 3)
                ]
                assert sorted(rows) == sorted(((), *kinds[z]))


def group(z, i):
    if i is None:
        return "-"
    return ("3w", "3n")[i] if z == 3 else "5"


@lru_cache(None)
def addresses(cols, d):
    allowed = frozenset(v for v in range(256) if v % 16 in cols)
    return tuple(
        frozenset(range(r, 256, d))
        for r in range(d)
        if r % 16 in cols and frozenset(range(r, 256, d)) <= allowed
    )


@lru_cache(None)
def widths(x, z, i, j, meet):
    # i and j give the ternary blocks modulo 9 for 432 and 576.
    # In a common block the binary columns of the two classes must be disjoint.
    kinds_z = kinds[z]
    masks = tuple(
        frozenset(v for v in range(256) if v % 16 in cols) for cols in kinds_z
    )
    none = (frozenset(),)
    target = narrow if z == 3 else wide
    left = addresses(target, 32) if x != z else none
    right = addresses(target, 64) if x != z else none
    u = addresses(kinds_z[i], 16) if i is not None else none
    v = addresses(kinds_z[j], 64) if j is not None else none
    assert meet == (i is not None and i == j)
    actual = set()
    for c, d, e, f in product(left, right, u, v):
        if c & d or (c | d) & (e | f) or (meet and e & f):
            continue
        loss = c | d
        assert all(loss <= mask for mask in masks)
        # For each parent block, evaluate all possible row types.
        line = []
        for t, mask in enumerate(masks):
            for flag in range(4):
                if (flag & 1 and t != i) or (flag & 2 and t != j):
                    line.append(-1)
                    continue
                q = mask - loss
                if flag & 1:
                    q = q - e
                if flag & 2:
                    q = q - f
                line.append(len(q))
        actual.add(tuple(line))
    assert len(actual) <= 1
    return next(iter(actual), None)


def deletions(x, z):
    if x != z:
        yield set(), set(), set()
        return
    # In this numbering r=27*i+9*j+3*k+l. Prefixes of length 1,2,3,4
    # after the region identify residues modulo 9,27,81,243 respectively.
    for a, b in product(range(6), range(18)):
        if z == 3 and (a // 3 or b // 9):
            continue
        A = set(range(9 * a, 9 * a + 9))
        B = set(range(3 * b, 3 * b + 3))
        if A & B:
            continue
        for r in range(54):
            if r not in A | B:
                yield A, B, {r}


def canonical(rows):
    # Permute siblings only. Zeros keep the positions of empty rows.
    for d in (3, 3, 3, 2):
        rows = tuple(
            tuple(sorted(rows[k : k + d], reverse=True)) for k in range(0, len(rows), d)
        )
    return rows[0]


def profiles(x, z):
    records = defaultdict(set)
    for A, B, C in deletions(x, z):
        dead = A | B | C
        for a, b in product((None, *range(6)), (None, 0, 1)):
            i = None if a is None else a // 3
            E = set() if i is None else set(range(9 * a, 9 * a + 9))
            F = set() if b is None else set(range(27 * b, 27 * b + 27))
            if E & (A | B) or F & A:
                continue
            meet = bool(E & F)
            sizes = widths(x, z, i, b, meet)
            if sizes is None:
                continue
            vec = tuple(
                0 if r in dead else sizes[4 * (r // 27) + int(r in E) + 2 * (r in F)]
                for r in range(54)
            )
            assert min(vec) >= 0 and len(E & F) == 9 * int(meet)
            records[group(z, i), group(z, b), len(E & F)].add(canonical(vec))
    return records


def flatten(tree):
    if isinstance(tree, int):
        return (tree,)
    return sum(map(flatten, tree), ())


def bands(tree, depth):
    if depth == 1:
        yield flatten(tree)
    else:
        for t in tree:
            yield from bands(t, depth - 1)


def clipped(row, c):
    return sum(min(n, c) for n in row)


def bounds(trees):
    allrows = {tuple(sorted(flatten(t), reverse=True)) for t in trees}
    lower = tuple(map(min, zip(*allrows)))
    assert lower in allrows
    for row in allrows:
        assert all(w <= v for w, v in zip(lower, row))
    limited = {}
    for b in range(2, 6):
        group_rows = {g for t in trees for g in bands(t, b)}
        assert all(len(g) == 243 // 3**b for g in group_rows)
        old = [clipped(lower[: 243 // 3**b], c) for c in caps]
        limit = [max(clipped(g, c) for g in group_rows) for c in caps]
        limited[b] = tuple(min(a, h) for a, h in zip(old, limit))
    return lower, limited


def combined(x):
    p, q = profiles(x, 3), profiles(x, 5)
    result = {}
    for (a, b, i), (c, d, j) in product(p, q):
        if (a == "-") == (c == "-") or (b == "-") == (d == "-"):
            continue
        name = (max(a, c), max(b, d), i + j)
        assert name not in result
        result[name] = p[a, b, i], q[c, d, j]
    return result


def run():
    frames()
    print("frames", sum(map(len, pairs.values())), "capacities", *caps)
    for x in (3, 5):
        cases = combined(x)
        assert len(cases) == (6 if x == 3 else 7)
        for key, (A, B) in sorted(cases.items()):
            print(str(x) * 3 + "D", *key)
            for z, records in [(3, A), (5, B)]:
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
