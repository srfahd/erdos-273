"""Count the union of exclusions on a fixed set of recorded coordinates."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from more420.projections import masks, PLACES
from more420.restore import excluded
from more70.check import grids, leaves
from opposite.coverage import grid, records


def lines(path):
    data = (root / path).read_text().splitlines()
    assert data[-1] == "PASS"
    return data


def fixed():
    # Keep a canonical representative of 40 relative to 28.
    hits = Counter()
    for s, h, p, a, b in product(
        range(2), range(2), range(2), (0, 1, 3, 5), (0, 1, 3, 5)
    ):
        k = f"{s}{h}{p}"
        if k in ("101", "111"):
            k += str(min(3, b))
            if b == 0:
                k += "Y" if a == 1 else "N"
        else:
            k += "2"
        hits[k] += 1
    assert {k: v * 4 for k, v in hits.items()} == dict(leaves())
    return hits


def restrictions():
    hits = fixed()
    counts = grids()
    counts.update({"333T": 1, "555T": 1})
    valid = {g + "-" + k for g in counts for k in hits}
    pairs = masks()
    assert set(pairs) == valid and len(valid) == 490
    bulk = set()
    for folder, cuts in (
        ("full331", ("331B", "335B", "551B", "553B")),
        ("by112", ("333B", "555B", "00", "01")),
    ):
        for g in cuts:
            lines(f"{folder}/{g}/replay.txt")
            bulk.add(g)
    qty = counts.copy()
    for g in bulk:
        qty[g] = 0
    for g in ("330", "550"):
        lines(f"by112/outside96/{g}/replay.txt")
        assert counts[g] == 32
        qty[g] = 8
    for g in ("35X", "53X"):
        lines(f"small96/{g}/replay.txt")
        assert counts[g] == 128
        qty[g] = 64
    assert sum(counts.values()) == 2048 and sum(qty.values()) == 1472
    lines("by112/LSX/replay.txt")
    for g in ("0S", "10", "11", "1S"):
        for prefix in ("", "large108/"):
            lines(f"small96/{prefix}{g}/replay.txt")
    surviving = Counter(grid(*a) for a, r in records().items() if r is None)
    assert all(v <= qty[g] for g, v in surviving.items())
    qty = {g: surviving[g] for g in counts}
    a40 = set()
    seen = set()
    for row in lines("more40/replay.txt")[1:-5]:
        case, name, t, provisional, partial, full = row.split()
        assert name in valid and int(partial) > 0
        seen.add((case, name))
        if case != "shared" and int(full) > 0:
            a40.add(name)
    assert len(seen) == 1386 and len(a40) == 26
    a60 = set()
    for row in lines("private60/more/replay.txt")[1:-2]:
        tag, provisional, partial, full = row.split()
        if int(full) > 0:
            g, k = tag.split("-")
            a60.update(g + "-" + x for x in hits if x[:3] == k[:3])
    a70 = excluded()
    a420 = {k for k, p in pairs.items() if len(p) == len(PLACES)}
    assert (a40 | a60 | a70 | a420) <= valid
    direct = {"0002", "0012", "1010N", "1013", "1110N", "1113"}
    active = {g for g, v in qty.items() if v}
    assert len(active) == 9
    for g in active:
        is_d = g in ("333D", "555D")
        folder = "bothD" if is_d else "allT"
        # The older geometry groups both values of 256 under 330. Only T survives.
        case = "330T" if g == "330" else g
        transcript = lines(f"{folder}/{case}/replay.txt")
        assert transcript[-3].split()[:2] == ["cells", "120" if is_d else "128"]
        assert {row.split("-")[1] for row in transcript[:-3]} == set(hits) - (
            {"1111"} if is_d else set()
        )
    for directory in (
        "all1111",
        "all1111/twin",
        "case000",
        "case555",
        "odd333",
        "g333",
        "lift331",
    ):
        lines(f"{directory}/replay.txt")
    lines("g333/same.txt")
    lines("lift331/transfer.txt")
    common = {f"{g}-{k}" for g in active for k in direct}
    last = {"333D-1111", "555D-1111"}
    # The D exclusions use the original grids, without removing 432 or 576.
    for transcript in (
        "pair330/replay",
        "pair330/locate",
        "marks378/replay",
        "all396/replay",
        "all336/replay",
    ):
        lines(transcript + ".txt")
    for test, n in (
        ("whole180", 128),
        ("inside180", 68),
        ("outside180", 56),
        ("G180", 20),
        ("G333", 16),
        ("oct400", 72),
    ):
        transcript = lines("pure576/" + test + ".txt")
        assert any(row.startswith(f"comparisons {n} ") for row in transcript)
    both = {"333D-1010Y", "555D-1010Y"}
    # Exhaust 300 and the four positions in region 1, then 000, 010,
    # 001 and every branch of 011 in the five listed T tuples.
    for folder, n in (("where180T", 162), ("inside180T", 272), ("outside180T", 172)):
        transcript = lines(folder + "/replay.txt")
        assert any(f"comparisons {n}" in row for row in transcript)
    for folder in ("inside180T", "outside180T"):
        lines(folder + "/partition.txt")
    five = set()
    for g, n in (
        ("330T", 16),
        ("331T", 176),
        ("335T", 176),
        ("551T", 20),
        ("553T", 20),
    ):
        transcript = lines(f"common180T/{g}/replay.txt")
        assert transcript[-3].split()[2:4] == ["comparisons", str(n)]
        assert int(transcript[-2].split()[1]) > 0
        five.add(("330" if g == "330T" else g) + "-1010Y")
    assert (common | last | both | five) <= valid
    assert {g + "-1010Y" for g in active} - both - five == {"333T-1010Y", "555T-1010Y"}
    # In 333T and 555T the additional tests force 180 into region 0,
    # then put 280 on G. The last split is by the location of 540.
    for transcript, n in (
        ("odd180T/333T/replay", 152),
        ("odd180T/555T/replay", 152),
        ("odd180T/end", 96),
        ("last240T/333T", 416),
        ("last240T/555T", 304),
        ("locate280T/replay", 64),
        ("locate420T/333T/replay", 134),
        ("locate420T/555T/replay", 128),
        ("child280T/replay", 36),
        ("hG555T/replay", 32),
        ("bands810T/replay", 32),
        ("last810T/S/replay", 32),
        ("last810T/R/replay", 64),
        ("g540T/replay", 32),
        ("away810T/replay", 8),
        ("in810T/replay", 56),
        *((f"force750T/{g}/replay", 144) for g in ("333T", "555T")),
        *(
            (f"p240T/{g}/{kind}", n)
            for g in ("333T", "555T")
            for kind, n in (("replay", 256), ("child", 128))
        ),
    ):
        data = lines(transcript + ".txt")
        assert any(row.split()[2:4] == ["comparisons", str(n)] for row in data[-4:])
        assert int(data[-2].split()[-1]) > 0
    for audit in ("odd180T/digits", "last240T/audit240", "in810T/audit810"):
        lines(audit + ".txt")
    final = {"333T-1010Y", "555T-1010Y"}
    assert both | five | final == {g + "-1010Y" for g in active}
    # For 270 in region 1 the three other addresses of 198 are excluded.
    for k, eligible in (
        ("1011", active),
        ("1111", {g for g in active if g.endswith("T") or g == "330"}),
    ):
        assert hits[k] == 4
        for part in ("small", "zero"):
            rows = lines(f"{part}{k}/replay.txt")
            assert {
                (
                    r.split()[0].removesuffix("T")
                    if r.startswith("330T ")
                    else r.split()[0]
                )
                for r in rows[:-3]
            } == eligible
            assert len(rows[:-3]) == len(eligible) and int(rows[-2].split()[-1]) > 0
    data = lines("one1011/replay.txt")
    assert data[-3].split()[:2] == ["cells", "28"] and int(data[-2].split()[-1]) > 0
    seven = {
        ("330" if row.startswith("330T") else row.split("-")[0]) + "-1011"
        for row in data[:-3]
    }
    for g in ("333T", "555T"):
        data = lines(f"third1011/{g}/replay.txt")
        assert (
            data[-3].split()[2:4] == ["comparisons", "26"]
            and int(data[-2].split()[-1]) > 0
        )
    data = lines("finish1011/replay.txt")
    assert (
        data[-3].split()[2:4] == ["comparisons", "8"] and int(data[-2].split()[-1]) > 0
    )
    lines("finish1011/audit.txt")
    closing = {"333T-1011", "555T-1011"}
    assert len(seven) == 7 and seven | closing == {g + "-1011" for g in active}
    return (
        hits,
        qty,
        pairs,
        (a40, a60, a70, a420, common, last, both, five, final, seven, closing),
    )


def run():
    hits, qty, pairs, steps = restrictions()
    print("first six labels", 2048, "remaining", sum(qty.values()))
    print("normalized assignments before", 2048 * sum(hits.values()))
    mass = {g + "-" + k: n * w for g, n in qty.items() for k, w in hits.items()}
    print("after geometry tests", sum(mass.values()))
    for reason, step in zip(
        (
            "40",
            "60",
            "70",
            "projections",
            "six keys",
            "1111",
            "1010Y",
            "1010Y-T",
            "1010Y-last",
            "1011-seven",
            "1011-last",
        ),
        steps,
    ):
        extra = sorted(t for t in step if mass[t] > 0)
        removed = sum(mass[t] for t in extra)
        for t in extra:
            mass[t] = 0
        print(reason, len(step), "additional", len(extra), removed, *extra)
    for k in ("1111",):
        alive = [t for t, w in mass.items() if w and t.endswith("-" + k)]
        assert len(alive) == 7 and all(mass[t] == 4 for t in alive)
        for t in alive:
            mass[t] = 1
        print("198 in region 1", k, len(alive), "removed", 3 * len(alive))
    for name, count in (
        ("odd1111T/replay", 46),
        ("even1111T/replay", 46),
        ("even1111T/extra", 40),
    ):
        data = lines(name + ".txt")
        assert f"comparisons {count} " in data[-3] and int(data[-2].split()[-1]) > 0
    lines("even1111T/audit.txt")
    assert int(lines("loc1111/replay.txt")[-2].split()[-1]) > 0
    for g in ("330", "331T", "335T", "551T", "553T"):
        assert mass[g + "-1111"] == 1
        mass[g + "-1111"] = 0
    print("1111 after locating 198 removed", 5)
    assert {t for t, w in mass.items() if w and t.endswith("-1111")} == {
        "333T-1111",
        "555T-1111",
    }
    data = lines("twins1111/replay.txt")
    assert data[-2].startswith("positive 89 ") and data[-3].split()[2:4] == [
        "comparisons",
        "99",
    ]
    data = lines("last555T/replay.txt")
    assert (
        data[-3].split()[2:4] == ["comparisons", "88"] and int(data[-2].split()[-1]) > 0
    )
    mass["555T-1111"] = 0
    print("555T-1111 removed", 1)
    data = lines("oddTwins1111/replay.txt")
    assert (
        data[-2].split()[2:4] == ["comparisons", "148"]
        and int(data[-2].split()[-1]) > 0
    )
    data = lines("evenTwins333/replay.txt")
    assert data[0] == "cells 2144 residual 16" and int(data[-2].split()[-1]) > 0
    data = lines("ninth540/replay.txt")
    assert (
        data[-3].split()[2:4] == ["comparisons", "112"]
        and int(data[-2].split()[-1]) > 0
    )
    lines("ninth540/audit.txt")
    assert mass["333T-1111"] == 1
    mass["333T-1111"] = 0
    print("333T-1111 removed", 1)
    assert {t.split("-")[1] for t, w in mass.items() if w} == {
        "0102",
        "0112",
        "1002",
        "1102",
        "1110Y",
    }
    assert all(mass[g + "-1110Y"] == 1 for g, n in qty.items() if n)
    assert all(not qty[g] for g in ("11", "1S", "35X", "53X"))
    assert all(
        not w for tag, w in mass.items() if tag.endswith(("-1010Y", "-1011", "-1111"))
    )
    data = lines("parityY/replay.txt")
    assert [r.split()[1] for r in data if r.startswith("stage ")] == ["0", "750", "180"]
    assert int(data[-2].split()[-1]) > 0 and data[-3].endswith("bounds 1260")
    previous = sum(w * (8 - len(pairs[t])) for t, w in mass.items())
    for g in sorted(g for g, n in qty.items() if n):
        tag = g + "-1110Y"
        assert mass[tag] == 1
        pairs[tag] = set(pairs[tag]) | set(product((3, 5), (0, 1)))
        assert len(pairs[tag]) == 4
    removed = previous - sum(w * (8 - len(pairs[t])) for t, w in mass.items())
    assert removed == 30
    print("small positions of 420 in 1110Y removed", removed)
    for name in (
        "loc1110Y",
        "why336Y",
        "digit1110Y",
        "G270Y",
        "G180Y",
        "even180Y",
        "odd180Y",
    ):
        lines(name + "/replay.txt")
    data = lines("next180Y/replay.txt")
    totals = {
        g: (int(n), int(lo), int(hi))
        for tag, g, n, lo, hi in (
            row.split() for row in data if row.startswith("tuple ")
        )
    }
    assert set(totals) == {"333T", "333D", "555D", "551T", "553T"}
    for g, n in (("333D", 18), ("555D", 12), ("551T", 17), ("553T", 17)):
        assert totals[g][0] == n and totals[g][1] > 0
        assert mass[g + "-1110Y"] == 1
        mass[g + "-1110Y"] = 0
    assert totals["333T"][0] == 24 and totals["333T"][2] < 0
    assert {t.split("-")[0] for t, v in mass.items() if v and t.endswith("-1110Y")} == {
        "330",
        "331T",
        "333T",
        "335T",
        "555T",
    }
    print("1110Y removed 4 333D 555D 551T 553T")
    data = lines("end1110Y/coverage.txt")
    assert data[-2] == "tuples 9 positions 864"
    for g in ("330", "331T", "333T", "335T", "555T"):
        assert f"{'330T' if g=='330' else g} 96" in data
        mass[g + "-1110Y"] = 0
    assert sum(mass.values()) == 576
    print("normalized assignments", sum(mass.values()))
    print("1110Y removed 5 330T 331T 333T 335T 555T")
    data = lines("loc198F/coverage.txt")
    expected = {
        ("330T" if g == "330" else g, k + "0Y")
        for g, n in qty.items()
        if n
        for k in ("010", "011", "100", "110")
    }
    assert data[6] == "initial 576 removed 540 remaining 36"
    assert len(data[7:-1]) == len(expected) == 36
    assert {tuple(row.split()) for row in data[7:-1]} == expected
    for t, w in mass.items():
        if w:
            assert w == 16 and t.split("-")[1] in ("0102", "0112", "1002", "1102")
            mass[t] = 1
    print("198 in region 1 and 270 in region 0", sum(mass.values()))
    data = lines("end100F/replay.txt")
    assert data[-3].startswith("files 17 ") and int(data[-2].split()[-1]) > 0
    tested = Counter()
    for r in data[:-3]:
        g, k, parity, n, v = r.split()
        assert int(v) > 0 and k == "1000Y"
        for h in ("LS" if parity == "A" else parity):
            tested[g, h] += 1
    assert tested == Counter((g, h) for g, k in expected if k == "1000Y" for h in "LS")
    for t in mass:
        if t.endswith("-1002"):
            mass[t] = 0
    assert sum(mass.values()) == 27
    print("normalized assignments", sum(mass.values()))
    print("1000Y removed 9")
    data = lines("quarter112F/replay.txt")
    assert (
        data[-2].split()[2:4] == ["comparisons", "54"] and int(data[-2].split()[-1]) > 0
    )
    assert {(r.split()[0], r.split()[1], r.split()[2]) for r in data[:-2]} == {
        (g, k, j) for g, k in expected if k[0] == "0" for j in "013"
    }
    assert {t.split("-")[1] for t, w in mass.items() if w} == {"0102", "0112", "1102"}
    for folder in ("loc330F", "loc378F", "loc396F"):
        data = lines(folder + "/replay.txt")
        assert int(data[-2].split()[-1]) > 0
    data = lines("last112F/replay.txt")
    assert len(data[:-2]) == 21
    last = Counter()
    for r in data[:-2]:
        g, k, parity, n, d, v = r.split()
        assert int(v) > 0
        for h in ("LS" if parity == "A" else parity):
            last[g, k, h] += 1
    assert last == Counter((g, k, h) for g, k in expected if k[0] == "0" for h in "LS")
    for t in mass:
        if t.endswith(("-0102", "-0112")):
            mass[t] = 0
    assert sum(mass.values()) == 9
    print("normalized assignments", sum(mass.values()))
    print("0100Y and 0110Y removed 18")
    data = lines("end110F/replay.txt")
    assert len(data[:-2]) == 38
    last = Counter()
    for r in data[:-2]:
        g, k, flags, branch, n, d, v = r.split()
        assert k == "1100Y" and flags in ("ELA", "ESA") and int(v) > 0
        for digit in ("HJG" if branch == "X" else branch):
            last[g, flags[1], digit] += 1
    assert last == Counter(
        (g, h, b) for g, k in expected if k == "1100Y" for h in "LS" for b in "HJG"
    )
    for t in mass:
        if t.endswith("-1102"):
            mass[t] = 0
    print("1100Y removed 9")
    assert not any(mass.values())
    print("surviving labels", sum(v > 0 for v in mass.values()))
    print("remaining normalized assignments", sum(mass.values()))
    print("grid tuples assignments with_420")
    for g in sorted(qty):
        group = {g + "-" + k: mass[g + "-" + k] for k in hits}
        print(
            g,
            qty[g],
            sum(group.values()),
            sum(v * (8 - len(pairs[t])) for t, v in group.items()),
        )
    print("PASS")


if __name__ == "__main__":
    run()
