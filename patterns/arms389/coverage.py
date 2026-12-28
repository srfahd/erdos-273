"""Finite case audit for the manifest. No price code or external imports."""

from collections import Counter
from itertools import product
from pathlib import Path
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def physical_widths(s):
    # Enumerate the addresses of 96, 192, 256 on the odd parity.
    arm = {x for x in range(256) if x % 16 == 11}
    rest = {x for x in range(256) if x % 8 == 7}
    deleted = {(d, x): set(range(x, 256, d)) for d in (32, 64) for x in range(1, d, 2)}
    out = Counter()
    for a, b, c in product(range(1, 32, 2), range(1, 64, 2), range(1, 256, 2)):
        cuts = (deleted[32, a] | {c}, deleted[64, b] | {c})
        pair = tuple((len(arm - k), len(rest - k)) for k in cuts)
        out[pair[::-1] if s else pair] += 1
    assert sum(out.values()) == 65536
    return out


def physical_rows(s, where):
    # In each small region fix the second digits of the two initial rows
    # to be 0,1. In region 3 digit 1 gives the narrow row.
    out = Counter()
    for a, b in product(range(9), range(27)):
        pair = []
        for z in (3, 5):
            live = [
                i
                for i in range(27)
                if i % 3 < 2
                and not (z == 5 - 2 * s and i % 9 == a)  # 108
                and not (z == where and i == b)  # 162
            ]
            pair.append((sum(z == 5 or i % 3 == 0 for i in live), len(live)))
        out[tuple(pair)] += 1
    assert sum(out.values()) == 243
    return out


def need_widths(s, a, b, cut, tag, mode, whole):
    top = {3: 39 + 4 * s, 5: 43 - 4 * s}
    return ((a, top[3], whole), (b, top[5], not b))


def enough_columns(actual, request):
    for (x, y), w in zip(actual, request):
        arm, total, whole = w
        if x < arm or x + y < total or (not whole and y < total - arm):
            return False
    return True


def enough_rows(actual, s, where, a, b, cut, *_):
    for (wide, total), z in zip(actual, (3, 5)):
        n = 18 - 3 * (z == 5 - 2 * s) - (z == where)
        need = n - (9 if z == 3 else 0)
        if wide < need or total < n:
            return False
    return True


def where486(cut, r):
    # r modulo 18, after normalization of the selected ternary rows.
    z = 3 * (r % 2) + r % 3
    if z in (2, 4):
        # Invisible in all four regions. We can assign a nominal cut in 3.
        z = 3
    if cut in (-1, 0, 1):
        return cut == -1 or cut == z
    if cut == 2:
        return z in (3, 5)
    assert cut in (10, 11, 12, 13)
    return z == (cut - 10) // 2 and (r % 9 >= 3) == (cut % 2)


def where352(tag, r):
    if r % 4 == 1:
        # A transformed odd address missing both arms can be moved to 3.
        r = 3
    if tag in (3, 7):
        return r % 8 == tag
    if tag == -88:
        return r % 2 == 0 and r != 8
    assert tag in (0, 8, 12, -8, -12)
    return tag == 0 or ((r == abs(tag)) == (tag > 0))


def ternary(mode, rows):
    # A row code -1 means outside region 1, including absence. Otherwise
    # 0,1,2 stand for 1,4,7 modulo 9 before permuting the second digit.
    a, b, c = rows
    if mode < 0:
        return rows[(126, 198, 396).index(-mode)] == -1
    if mode == 0:
        return True
    if mode == 1:
        return a == b and a >= 0
    assert mode == 2
    if -1 in rows or a == b:
        return False
    return True


def audit(manifest):
    names = set()
    leaves = {}
    for line in manifest.read_text().splitlines():
        name, *info = line.split()
        assert name not in names and (manifest.parent / name).is_file()
        names.add(name)
        s, where, a, b, cut, *trailing = map(int, info)
        assert len(trailing) <= 2 and (s, where) in ((0, 5), (1, 3), (1, 5))
        tag, mode = (trailing + [0, 0])[:2]
        # A whole-region comparison in 3 needs the indicated A width
        # on narrow rows, but only the total width on broad rows.
        with gzip.open(manifest.parent / name) as f:
            whole = not any(k[:2] == ["p", 3] and k[2] > 1 for k, v in json.load(f))
        leaves.setdefault((s, where), []).append((a, b, cut, tag, mode, whole))
    gaps = 0
    for s, where in ((0, 5), (1, 3), (1, 5)):
        params = leaves[s, where]

        def mask(test):
            return sum(1 << i for i, leaf in enumerate(params) if test(*leaf))

        # Group together states with identical sets of applicable leaves.
        blocks = [
            (physical_widths(s), lambda x, *p: enough_columns(x, need_widths(s, *p))),
            (physical_rows(s, where), lambda x, *p: enough_rows(x, s, where, *p)),
            (Counter(range(18)), lambda x, *p: where486(p[2], x)),
            (Counter(range(16)), lambda x, *p: where352(p[3], x)),
            (Counter(product(range(-1, 3), repeat=3)), lambda x, *p: ternary(p[4], x)),
        ]
        states = Counter({(1 << len(params)) - 1: 1})
        for block, compatible in blocks:
            split = Counter()
            for x, count in block.items():
                split[mask(lambda *p: compatible(x, *p))] += count
            nxt = Counter()
            for i, ni in states.items():
                for j, nj in split.items():
                    nxt[i & j] += ni * nj
            states = nxt
        n = sum(states.values())
        assert n == 65536 * 243 * 18 * 16 * 64
        print(
            "side",
            s,
            "region",
            where,
            "leaves",
            len(params),
            "tuples",
            n,
            "uncovered",
            states[0],
        )
        gaps += states[0]
    assert gaps == 0, gaps
    print("PASS")


if __name__ == "__main__":
    audit(
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).with_name("manifest.txt")
    )
