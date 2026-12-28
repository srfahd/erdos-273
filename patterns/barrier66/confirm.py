"""Exact prefix values on the entire finite menu for the six integral points."""

from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from barrier0100.confirm import (
    caps,
    regions,
    tables,
    revised,
    validate,
    margins,
    jumps,
    scale,
)

words = ("0100000", "0100100", "0100103", "0101000", "0101100", "0101103")


@cache
def aligned(d, z, h):
    if z > 1:
        return (Q(),) * 4

    def loss(q):
        n = (
            200 * (2 - z + (q == 0) + (z == h and q % 2 == 0))
            + 40 * (z == 0)
            + 40 * (q % 2 == 0)
            + 8
        )
        return Q(max(0, min(800, n) - d), 1000 - d)

    a, b, c, e = sorted(loss(q) for q in range(4))
    assert a == b
    return (c + e) / 2, b, a, a


def physical(d, z, v, h):
    H = aligned(d, z, h)
    return (H[0] + H[1]) / 2 if v == 1 else min(H)


def read(word, path, K):
    loc, X = validate(word, json.loads(path.read_text()), K)
    assert len(loc) == 560 and all(len(r) == 1 for r in loc.values())
    assert all(loc[m] == {0: scale} for m in (100, 150, 250))
    return loc, X


def run():
    note, update = map(Path, sys.argv[1:3])
    tables(note)
    K, E = revised(note, update)
    assert E == 64
    menu = caps()
    assert [len(menu[z]) for z in regions] == [218, 224, 236, 241]
    assert set(words) == {p.stem for p in here.glob("*.json")}
    print("word tests split floor z d5 d7 d11")
    for word in words:
        loc, X = read(word, here / (word + ".json"), K)
        gap, z, c = min(
            margins(z, int(word[3]), menu[z], loc, X, aligned, physical)
            for z in regions
        )
        assert gap > 0
        print(
            word, sum(map(len, menu.values())), 0, gap * 10**15 // 1, z, *c, flush=True
        )
        jumps.cache_clear()
    print("PASS")


if __name__ == "__main__":
    run()
