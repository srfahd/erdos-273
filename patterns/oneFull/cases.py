"""Reconstruct the branches from positions and check both sets of transcripts.

No certificate verifier or table of representative cases is imported. Run the
linked package verifiers separately to recompute the numerical comparisons.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")

root = Path(__file__).resolve().parents[1]
orientations = ("101", "111")
quarters = range(4)
flip = (2, 1, 0, 3)


def mask(missing):
    return "".join(str(i) for i in quarters if i != missing)


def previous_tests(groups):
    # In sixQuarters two fixed first masks use the other representative
    # for the orbit of 013 in the second mask.
    for ori, n in product(orientations, (2, 3)):
        for a, b in product(combinations(quarters, n), combinations(quarters, 5-n)):
            def images(x):
                return ("".join(map(str, x)), "".join(sorted(str(flip[i]) for i in x)))
            x, y = min(zip(images(a), images(b)))
            if x in ("02", "13") and y == "013":
                y = "123"
            groups["sixQuarters"][f"{ori}-{x}-{y}"] += 1

    # allLeft only omits one quarter on the side of 150. The quarter
    # of 88 is specified only where the omitted quarter is fixed by flip.
    for ori, a, r, z, j in product(orientations, quarters, quarters, range(2), range(9)):
        case = "L" if z == 0 else ("B" if j % 3 == 0 else "C")
        if ori == "111" and a == 1 and case == "L":
            case += str(min(r, flip[r]))
        groups["allLeft"][f"{ori}-{min(a, flip[a])}{case}"] += 1


def prerequisites(groups, ori, pair):
    special = pair == "012-012"
    prefix = f"{ori}-{pair}"
    for left, right, labels in (
        ("third378", "all378", (378,)),
        ("powerPair", "allPair", (250, 270, 280, 420)),
        ("powerOdd", "allOdd", (112, 240, 336, 462)),
        ("power270", "thirds270", (0, 1)),
        ("powerMore", "allMore", (336, 462)),
    ):
        for label in labels:
            groups[left if special else right][f"{prefix}-{label}"] += 1
    for m in (198, 330, 396):
        if not special:
            groups["allThree"][f"{prefix}-{m}"] += 1
        else:
            for r in quarters:
                q = min(r, flip[r]) if ori == "111" and m != 330 else 4
                groups["powerThree"][f"{prefix}-{m}-{q}"] += 1


def power_suffix(ori, h, r, x, y, w, t):
    # h is the half of 420, r the quarter of 88, x,y the eighths
    # of 112 and 336, and w,t the half and third of 396.
    if h == 1:
        return "199999"
    if r != 3:
        return f"0{min(r, flip[r])}9999"
    if x % 4 == 2:
        x -= 2
        y = 4*(y//4) + flip[y % 4]
    if ori == "111" or x % 4 != 0:
        return f"03{x % 4}999"
    # Move x to 0. Only its sibling cannot be freely exchanged.
    y = (0 if x == y else 4) if y % 4 == 0 else y % 4
    if y not in (2, 4):
        return f"030{y}99"
    return f"030{y}{w}{int(t != 0) if w else 9}"


def special_pair(groups, ori):
    for h, r, x, y, w, t in product(range(2), quarters, range(8), range(8), range(2), range(3)):
        suffix = power_suffix(ori, h, r, x, y, w, t)
        groups["power420"][f"{ori}-012-012-{suffix}"] += 1
    # With 420 in R1, use the quarter of 280, half of 420, quarter
    # of 88 and third of 198. The third of 126 has been fixed to 0.
    for q, h, r, i in product(quarters, range(2), quarters, range(3)):
        if q % 2:
            groups["side280"][f"{ori}-{q}"] += 1
            continue
        if q == 2:
            r = flip[r]
        if h == 0:
            groups["joint378"][f"{ori}-{r}"] += 1
        else:
            digit = int(i != 0) if ori == "101" and r == 3 else 3
            groups["right420"][f"{ori}-{r}-{digit}"] += 1


def terminal(ori, pair, z, h, r, i, w, t):
    # z,h locate 420, r locates 88, i locates 198, w,t locate 396.
    # Keep 126 in third 0. If i != 0, send its third to 1 and carry
    # the third of 396 along. Otherwise the two other thirds are equivalent.
    split = ori == "111" and pair in ("023-012", "023-013")
    if i == 2:
        t = (0, 2, 1)[t]
    elif i == 0:
        t = int(t != 0)
    if z == 1:
        if r != 3:
            return "thirds420", f"{r}3288"
        case = "302" if i == 0 else f"31{h}"
        suffix = f"{w}{t}" if split and case in ("302", "311") else "88"
        return "thirds420", case + suffix
    if h == 1:
        return "other420", "199"
    if r % 2 == 0:
        if split or (ori == "111" and pair in ("013-013", "013-123")):
            half = w if i != 0 and split and pair == "023-013" else 9
            return "other420", f"0{int(i != 0)}{half}"
        return "other420", "099"
    if r == 1:
        return "odd88R0", "13088"
    suffix = f"{w}{t}" if split else "88"
    if i == 0:
        return "odd88R0", "300" + suffix
    return "together", "310" + suffix


def enumerate_cases():
    groups = defaultdict(Counter)
    previous_tests(groups)
    pairs = Counter()
    for ori, a, b in product(orientations, quarters, quarters):
        # A and B omit a and b. The same flip acts on both masks and on 88.
        swap = (a, b) < (flip[a], flip[b])
        if swap:
            a, b = flip[a], flip[b]
        pair = mask(a) + "-" + mask(b)
        pairs[ori, pair] += 1
        prerequisites(groups, ori, pair)
        if pair == "012-012":
            special_pair(groups, ori)
            continue
        for z, h, r, i, w, t in product(range(2), range(2), quarters, range(3), range(2), range(3)):
            group, tail = terminal(ori, pair, z, h, flip[r] if swap else r, i, w, t)
            groups[group][f"{ori}-{pair}-{tail}"] += 1
    assert Counter(pairs.values()) == {1: 8, 2: 12}
    return groups


def read(group, mode, expected):
    lines = (root / group / (mode + ".txt")).read_text().splitlines()
    header = lines[0].split()
    assert header[:2] == ["case", "tests"] and header[-1] == "margin"
    records = {}
    for line in lines[1:]:
        fields = line.split()
        assert len(fields) == len(header)
        tag = fields[0]
        row = dict(zip(header[1:], map(int, fields[1:])))
        assert tag not in records and row["tests"] > 0 and row["margin"] > 0
        if "base" in row:
            assert row["base"] + row[header[-2]] == row["margin"]
        records[tag] = row
    assert set(records) == set(expected), (group, mode, set(records) ^ set(expected))
    return records


def main():
    groups = enumerate_cases()
    print("ordered pairs 32 representatives 20")
    print("package positions comparisons tests minimum_fast minimum_signed")
    for group in (
        "sixQuarters", "allLeft", "third378", "powerPair", "powerThree", "powerOdd",
        "power270", "powerMore", "power420", "side280", "joint378", "right420",
        "all378", "allPair", "allThree", "allOdd", "thirds270", "allMore",
        "thirds420", "other420", "odd88R0", "together",
    ):
        counts = groups[group]
        fast, signed = (read(group, mode, counts) for mode in ("fast", "signed"))
        assert all(fast[k]["tests"] == signed[k]["tests"] for k in counts)
        print(group, sum(counts.values()), len(counts), sum(r["tests"] for r in fast.values()),
              *(min(r["margin"] for r in table.values()) for table in (fast, signed)))
    last = ("thirds420", "other420", "odd88R0", "together")
    parts = [sum(groups[name].values()) for name in last]
    assert sum(parts) == 2*15*2*2*4*3*2*3
    print("terminal positions outside 012/012", sum(parts), "by package", *parts)
    print("PASS")


if __name__ == "__main__":
    main()
