"""Recover the ternary and binary orbits and check the last branches from transcripts."""
from functools import cache
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]


@cache
def records(block):
    rows = []
    for mode in ("fast", "signed"):
        path = root / block / (mode + ".txt")
        lines = [line.split() for line in path.read_text().splitlines()[1:]]
        assert lines and all(int(row[-1]) > 0 and int(row[1]) > 0 for row in lines), block
        assert len({row[0] for row in lines}) == len(lines), block
        rows.append({row[0]: int(row[1]) for row in lines})
    assert rows[0] == rows[1], block
    return set(rows[0])


def reduced(q, i, d, y, u, e, h):
    # The quarter of 40 is 1. Exchange quarters 0 and 2, then children of 112.
    if q == 2:
        q, i = 0, i ^ 2
    if q in (1, 3):
        i = 0
    i %= 4
    # In R1 fix 126 on third 0 and any 270 on ninth 0 (B) or 1 (C).
    # B normalizes the third e of 396 first. D and F normalize y of 198 first.
    if ((d == "B" and (e == 2 or e == 0 and y == 2))
            or (d in "DF" and (y == 2 or y == 0 and e == 2))):
        e, y, u = -e % 3, -y % 3, (-u % 3) + 3 * (u // 3)
    # A ninth distinct from 270 in the same third has one nonfixed orbit.
    r = u % 3
    if d == "B" and r == 0 and u != 0:
        r = 3
    if d == "C" and r == 1 and u != 1:
        r = 4
    return f"{q}{d}L{i}{y}{r}{e}{h}"


def check(blocks, expected):
    got = set()
    for name in blocks.split():
        got.update(key[:8] for key in records(name))
    assert got == expected, (blocks, sorted(expected - got), sorted(got - expected))
    print("prefixes", len(got), blocks)


def prefixes():
    raw = list(product(range(4), range(0, 8, 2), "BCDF", range(3), range(9), range(3), range(2)))
    cases = {reduced(*row) for row in raw}
    assert (len(raw), len(cases)) == (10368, 688)
    print("raw", len(raw), "representatives", len(cases))
    for group in ("tripleDV", "half280Q", "three336Q all296DV even336DV", "parity400Q"):
        check(group, cases)
    check("freeQ1DV", {k for k in cases if k[0] == "1"})
    cases = {k for k in cases if k[0] != "1"}
    check("active180Q", {k for k in cases if k[0] == "3"})
    check("meet198DV meet02DV meet30DV", {k for k in cases if k[4] != k[6]})
    cases = {k for k in cases if k[4] == k[6]}
    check("opposite180Q", {k for k in cases if k[0] == "3"})
    check("meet378DV meet378twoDV meet378threeDV", {k for k in cases if k[5] not in "03"})
    cases = {k for k in cases if k[5] in "03"}
    for group in ("opposite0180Q", "active0180Q", "second180Q inside180Q", "match352DV second352DV"):
        check(group, {k for k in cases if k[0] == "0"})
    check("half180Q", cases)
    for group in ("outer180Q", "inner180Q"):
        check(group, {k for k in cases if k[0] == "3"})
    check("common0Q", {k for k in cases if k[4] == "0"})
    cases = {k for k in cases if k[4] != "0"}
    check("right240Q right3240Q", cases)
    for group in ("half420Q", "other420Q"):
        check(group, {k for k in cases if k[0] == "0"})
    check("discount126Q discount3126Q double126Q", {k for k in cases if k[1] == "B"})
    cases = {k for k in cases if k[1] != "B"}
    check("close02Q end0CQ", {k for k in cases if k[0] == "0"})
    cases = {k for k in cases if k[0] == "3"}
    check("third352DV", cases)
    for group in ("even396Q", "half3DFQ half3CQ"):
        check(group, {k for k in cases if k[7] == "0"})
    cases = {k for k in cases if k[7] == "1"}
    for group in ("cross3Q", "right3DFQ"):
        check(group, {k for k in cases if k[1] != "C"})
    cases = {k for k in cases if k[1] == "C"}
    check("right3420C", cases)
    check("join3CQ", {k for k in cases if k[4] == "1"})
    cases = {k for k in cases if k[4] == "2"}
    assert cases == {"3CL02021"}
    for block in ("cross3C", "cross3C0", "single280Q"):
        check(block, cases)


# Keep 112 fixed in eighth 0 and 88 in quarter 3. Use quarter p of 280,
# eighths i,f,e of 336,400,240, and sixteenth r of 352.
slots = tuple(product((0, 2), range(0, 8, 2), range(3, 16, 4), range(8), range(8)))


@cache
def orbit(slot):
    p, i, r, f, e = slot
    out = set()
    for a, b, c in product((0, 4), repeat=3):
        flip = (0, a, b, c)
        for high in (0, 8):
            out.add((p, i ^ flip[i % 4], (r ^ c) ^ high, f ^ flip[f % 4], e ^ flip[e % 4]))
    return out


@cache
def matched(mask):
    assert len(mask) == 5
    basis = {s for s in slots if all(c == "9" or int(c) == x for c, x in zip(mask, s))}
    assert basis, mask
    return set().union(*(orbit(s) for s in basis))


def cases_df():
    # Coordinates of the digits are 270, 240, 180 in this order.
    expected = set(product("012", slots, product("DSF", repeat=3)))
    covered = set()
    for row in records("cross3Q") | records("right3DFQ"):
        mask, rule, w = row[8:13], row[13], row[14]
        for x, y, z in product("DS" if row[1] == "D" else "F", "DSF", "DSF"):
            ok = {"U": True, "K": True, "A": x == "S", "D": x == y == "D",
                  "F": y == "F", "S": y == "S", "E": (x, y, z) == ("F", "D", "D"),
                  "G": (x, y, z) == ("F", "D", "F"), "T": (x, y, z) == ("F", "D", "S")}
            if ok[rule]:
                covered.update((w, slot, (x, y, z)) for slot in matched(mask))
    assert expected == covered
    print("D F placements", len(expected), "remaining", len(expected - covered))


def cases_c():
    # Check both choices of y at every location w of 420 after h=1 for 396.
    for y, w in product("12", "012"):
        prefix = "3CL0" + y + "0" + y + "1"
        allowed = set(slots)
        if w == "0":
            for row in records("join3CQ"):
                if row[:8] == prefix:
                    i, f, r = row[8:]
                    allowed -= matched("9" + i + r + f + "9")
        else:
            for row in records("right3420C"):
                if row[:8] == prefix and int(w) == 1 + int(row[8]):
                    i, f = row[9:]
                    allowed -= matched("9" + i + "3" + f + "9")
        assert allowed == (set(slots) if y == "2" and w != "2" else set())
        print("C thirds", y, "420", w, "slots", len(allowed))

    # Coordinates of the digits are now 180 and 240. The digit of 60 is
    # impossible on K, and that of 40 on quarter 1, by privacy of 240.
    used = set()
    for w, block in (("0", "cross3C0"), ("1", "cross3C")):
        initial = {(s, x, y) for s, x, y in product(slots, "DSF", "DSF")
                   if not (s[4] % 2 and y == "S") and not (s[4] % 4 == 1 and y == "D")}
        left = initial.copy()
        for row in records(block):
            assert row[14] == w
            mask, rule = row[8:13], row[13]
            for x, y in product("DSF", repeat=2):
                ok = {"U": True, "K": y == "D", "P": y == "F", "E": x == y == "D",
                      "F": y == "F", "S": y == "S", "G": x == "F", "T": x == "S"}
                if ok[rule]:
                    left.difference_update((s, x, y) for s in matched(mask))
        assert (len(initial), len(left)) == (13824, 48 if w == "0" else 16)
        # For each residual configuration, use *one* simultaneous permutation
        # of its binary slots. Then test every possible digit of 280.
        for slot, x, y in left:
            assert x == y == "D"
            normalized = {s for s in orbit(slot) if s[1] in (2, 4) and s[2:] == (3, 1, 7)}
            assert len(normalized) == 1
            base = "3CL02021" + "".join(map(str, normalized.pop())) + "K" + w
            for digit in (10, 30, 40, 60, 100):
                group = "S" if digit == 60 else "F" if digit == 100 else "D"
                assert base + group in records("single280Q")
                used.add(base + group)
        print("C final", w, "placements", len(initial), "pending", len(left),
              "with digits", 5 * len(left), "remaining", 0)
    assert used == records("single280Q") and len(used) == 18


if __name__ == "__main__":
    prefixes()
    cases_df()
    cases_c()
    print("PASS")
