"""Audit all physical congruence partitions and placement implications at (10,6)."""

import gzip, json
from pathlib import Path
from itertools import permutations, product
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")


def points(a, b):
    small = {4: 0, 6: 1, 12: 2, 16: 2, 18: 0, 36: a, 72: b}
    return {x for x in range(144) if all(x % m != r for m, r in small.items())}


def zone(y):
    return y % 3 + 3 * (y % 2)


def usual(x):
    y = (x + 1) % 144
    if y % 2 and y % 3 != 2:
        y = (y + 64 * (1 - 2 * (y % 3))) % 144
    return y


T = {usual(x) for x in points(10, 6)}


def rows(U):
    return {
        r: tuple(sorted(x % 16 for x in U if x % 9 == r and x % 2)) for r in range(9)
    }


def signature(U):
    return sorted(sorted(U[d + 3 * j] for j in range(3)) for d in range(3))


def relabel(X):
    U = rows({usual(x) for x in X})
    V = rows(T)
    if signature(U) != signature(V):
        return
    for p in permutations(range(3)):
        step = {}
        for d in range(3):
            for q in permutations(range(3)):
                if all(U[d + 3 * j] == V[p[d] + 3 * q[j]] for j in range(3)):
                    step.update({d + 3 * j: p[d] + 3 * q[j] for j in range(3)})
                    break
        if len(step) == 9:
            break
    assert len(step) == 9
    M = []
    for x in range(144):
        y = usual(x)
        if y % 2:
            y = (y + 64 * (step[y % 9] - y % 9)) % 144
        M.append(y)
    if {M[x] for x in X} != T:
        return
    assert len(set(M)) == 144
    for m in range(2, 145, 2):
        if 144 % m == 0:
            assert all(y % m == M[x % m] % m for x, y in enumerate(M))
    assert all((x + y) % 2 == 1 for x, y in enumerate(M))
    return M


def geometry():
    frames = {}
    for a, b in product(range(36), range(72)):
        M = relabel(points(a, b))
        if M is None:
            continue
        row = {x % 6 for x, y in enumerate(M) if zone(y) == 5}
        assert len(row) == 1
        frames[a, b] = row.pop()
    print("pairs with exact grid and inverse code 5", frames)
    assert len(frames) == 12
    assert all(a in (10, 22, 34) for a, b in frames)
    assert all(r == (4 if b in (6, 30) else 0) for (a, b), r in frames.items())


def paths():
    C = json.load(gzip.open(Path(__file__).with_name("paths.gz")))
    extra = json.load(gzip.open(Path(__file__).with_name("extra.gz")))
    assert C.keys().isdisjoint(extra)
    C.update(extra)
    paths = {
        "".join(x) for x in product("035", "0135", "03", "0135", "0135", "03", "03")
    }
    cells = {word: {x for x in paths if x.startswith(word)} for word in C}
    assert all(cells.values())
    A = set().union(*cells.values())
    assert len(A) == sum(map(len, cells.values()))
    print("leaves, covered, rest", len(cells), len(A), len(paths - A))
    print("surviving prefixes", Counter(x[:4] for x in sorted(paths - A)))
    assert all(x[0] == "0" and x[1] in "01" and x[3] in "01" for x in paths - A)
    assert all(x[5] == "0" for x in paths - A if x[:2] == "00")
    halves = json.load(gzip.open(Path(__file__).with_name("split.gz")))
    removed = {key.split("-")[0] for key in halves}
    assert removed == {"0100133", "0101130"}
    assert set(halves) == {
        w + "-" + b for w in removed for b in ("00", "01", "10", "11")
    }
    assert removed <= paths - A
    left = paths - A - removed
    assert len(left) == 63 and {w for w in left if w[5] == "3"} == {"0100130"}
    print("removed by halves", sorted(removed))
    print("surviving words", len(left))
    for word in sorted(left):
        print(word)
    # Unnormalized placements. Use code 3 for a nominal destination of a
    # multiple of 3 that misses all live regions (codes 2 and 4).
    counted = 0
    binary = 0
    survivors = set()
    for values in product("012345", "012345", "03", "012345", "012345", "03", "03"):
        swap = values[0] == "1"

        def norm(i, v):
            if i in (2, 5, 6):
                return v
            if v in "24":
                return "3"
            if swap and v in "01":
                return str(1 - int(v))
            return v

        x = "".join(norm(i, v) for i, v in enumerate(values))
        assert x in paths
        counted += 1
        if x not in A:
            assert all(values[i] in "01" for i in (0, 1))
            assert values[3] in "01"
            if values[0] == values[1]:
                assert values[5] == "0"
        if values[5] == "3":
            for bit28, bit40, bit60 in product((0, 1), repeat=3):
                binary += 1
                bits = str(bit40 ^ bit28) + str(bit60 ^ bit28)
                if x not in A and x + "-" + bits not in halves:
                    survivors.add("".join(values))
    assert survivors == {"0100130", "1001030"}
    print("raw tuples", counted)
    print("tuples with code 3 at 70 including three bits", binary)
    print("remaining orientations", sorted(survivors))


if __name__ == "__main__":
    geometry()
    paths()
    print("PASS")
