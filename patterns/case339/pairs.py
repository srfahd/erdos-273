"""Recompute the profiles of all essential placements at 36 and 72."""

from itertools import product
import roots as r


def classify():
    for m in (36, 72):
        del r.g[0][0][m]
    groups = {}
    for a, b in product(range(36), range(72)):
        A = {x for x in r.U if x % 36 == a}
        B = {x for x in r.U if x % 72 == b}
        if not (A - B and B - A):
            continue
        free = sorted(set(r.U) - A - B)
        tags = list(
            zip(
                r.rows.profiles(free, 4, 2), *(r.rows.third(free, m) for m in r.g[0][0])
            )
        )
        sig = tuple(tuple(sorted(t)) for t in (tags[:3], tags[3:]))
        groups.setdefault(sig, (free, []))[1].append((a, b))
    return groups


def run():
    groups = classify()
    assert len(groups) == 15 and sum(len(g) for _, g in groups.values()) == 760
    closed = 0
    for j, (free, group) in enumerate(groups.values()):
        # 16 has residue 2. Intersections use gcd 4 and 8 respectively.
        flags = {a % 2 == b % 2 == 0 and (a % 4 == 2 or b % 8 == 2) for a, b in group}
        assert len(flags) == 1
        if not flags.pop():
            continue
        r.X = r.Check(free, r.g)
        assert tuple(z for z, n in enumerate(r.X.ms) if n) == r.Z
        r.price.cache_clear()
        r.pairs.clear()
        cert = r.read_cert(f"noW{j}")
        v = r.verify(cert, {10: 0, 22: 0, 28: 0, 40: 0}, even_specific=(30, 42, 60))
        assert v > 0
        print(j, group[0], len(group), v * 10**15 // 1, flush=True)
        closed += len(group)
    assert closed == 387
    print("Removed", closed, "remaining", 760 - closed)
    print("PASS")


if __name__ == "__main__":
    run()
