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
    return hits, qty, pairs, (a40, a60, a70, a420)


def run():
    hits, qty, pairs, steps = restrictions()
    print("first six labels", 2048, "remaining", sum(qty.values()))
    print("normalized assignments before", 2048 * sum(hits.values()))
    mass = {g + "-" + k: n * w for g, n in qty.items() for k, w in hits.items()}
    print("after geometry tests", sum(mass.values()))
    for reason, step in zip(("40", "60", "70", "projections"), steps):
        extra = sorted(t for t in step if mass[t] > 0)
        removed = sum(mass[t] for t in extra)
        for t in extra:
            mass[t] = 0
        print(reason, len(step), "additional", len(extra), removed, *extra)
    # Only one of the two remaining tuples of 35X is 355T.
    assert (
        lines("t355/replay.txt")[0]
        == "verified partition excluding 1110Y-LSL 111 of 112"
    )
    assert qty["35X"] == 2 and hits["1110Y"] == 1
    assert {a for a, r in records().items() if r is None and grid(*a) == "35X"} == {
        (3, 5, z, 5, 5, 3) for z in (3, 5)
    }
    before = sum(mass.values())
    for k, w in hits.items():
        t = "35X-" + k
        assert mass[t] == 2 * w
        if k != "1110Y":
            mass[t] -= w
    assert before - sum(mass.values()) == 127
    print("355T additional", before - sum(mass.values()))
    print("surviving labels", sum(v > 0 for v in mass.values()))
    print("remaining normalized assignments", sum(mass.values()))
    print("with eight placements of 420", 8 * sum(mass.values()))
    print(
        "after individual projections",
        sum(w * (8 - len(pairs[t])) for t, w in mass.items()),
    )
    print("grid tuples assignments with_420")
    for g in sorted(qty):
        group = {g + "-" + k: mass[g + "-" + k] for k in hits}
        print(
            g,
            qty[g],
            sum(group.values()),
            sum(v * (8 - len(pairs[t])) for t, v in group.items()),
        )
    assert mass["555T-1110Y"] > 0 and (0, 0) not in pairs["555T-1110Y"]
    print("PASS")


if __name__ == "__main__":
    run()
