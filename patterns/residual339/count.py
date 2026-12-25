"""Cross-check the arithmetic description of the survivors against the signatures."""

import sys
from pathlib import Path
from itertools import product

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "case339"))
import pairs


def run():
    groups = pairs.classify()
    assert len(groups) == 15
    initial = set()
    for _, group in groups.values():
        flags = {a % 2 == b % 2 == 0 and (a % 4 == 2 or b % 8 == 2) for a, b in group}
        assert len(flags) == 1
        if not flags.pop():
            initial.add(tuple(group))
    assert len(initial) == 8
    split = {g[0]: set(g) for g in initial}
    assert {k: len(v) for k, v in split.items()} == {
        (0, 4): 162,
        (0, 6): 54,
        (0, 54): 9,
        (2, 11): 36,
        (0, 11): 36,
        (11, 0): 54,
        (11, 2): 18,
        (11, 35): 4,
    }
    remaining = set()
    for k in sorted(split):
        removed = k in ((0, 4), (0, 6), (0, 54), (2, 11), (11, 2), (0, 11))
        if not removed:
            remaining.update(split[k])
        print(k, len(split[k]), "excluded" if removed else "retained")
    A = (11, 35)
    B = (11, 35, 47, 71)
    assert split[0, 11] == set(product(range(0, 36, 4), B))
    assert split[11, 0] == {
        (a, b) for a, b in product(A, range(0, 72, 2)) if b % 8 != 2
    }
    assert split[11, 2] == set(product(A, range(2, 72, 8)))
    assert split[11, 35] == {(a, b) for a, b in product(A, B) if b % 36 != a}
    assert len(remaining) == 58
    print("Pairs", sum(map(len, split.values())), "remaining", len(remaining))
    print("PASS")


if __name__ == "__main__":
    run()
