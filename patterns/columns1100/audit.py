"""Physical audit of the extra binary cuts when all three row cuts agree."""

from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from routes389.audit import T, zone
from rows103.audit import audit_small

small = (3, 5)
live = (0, 1, *small)


def masks():
    # The complete transformed domain at 256 x 243. Preserve joint addresses
    # across rows. Each row is a bit set of binary residues modulo 256.
    byrow = defaultdict(int)
    for x in range(256 * 243):
        if x % 144 in T and zone(x) in small:
            byrow[zone(x), x % 243] |= 1 << (x % 256)
    result = {}
    for z in small:
        hist = Counter(bits for (d, _), bits in byrow.items() if z == d)
        assert sorted((mask.bit_count(), count) for mask, count in hist.items()) == (
            [(16, 27), (48, 27)] if z == 3 else [(48, 54)]
        )
        result[z] = hist
    return result


def digits(d):
    # For 96 and 192 the ternary digit is fixed, leaving one residue
    # modulo 32 and 64 respectively. Include a missing label.
    return (0,) + tuple(sum(1 << x for x in range(r, 256, d)) for r in range(1, d, 2))


def partition(t):
    counts = Counter()
    opposite = 8 - t
    for a, b, c in product(live, live, (0, 3)):
        flags = {
            "L": a in (0, 1),
            "E": a == t,
            "O": a == opposite and b in (0, 1, t),
            "D": a == b == opposite and c == 0,
            "T": a == b == opposite and c == 3,
        }
        assert sum(flags.values()) == 1
        counts.update(k for k, v in flags.items() if v)
    assert counts == {"L": 16, "E": 8, "O": 6, "D": 1, "T": 1}


def audit(t, hist):
    partition(t)
    # The three row cuts can erase at most 9+3+1 widest rows.
    # Check every column mask against BOTH physical row widths before
    # row deletion, so the estimate is uniform over all row placements.
    other = 8 - t
    for key in "LEODT":
        a, b, c = (
            digits(32) if key != "L" else (0,),
            digits(64) if key in "DT" else (0,),
            digits(256) if key == "T" else (0,),
        )
        place = t if key == "E" else other
        lim = {z: int(key == "T") for z in small}
        if key != "L":
            lim[place] += 8
        if key in "DT":
            lim[other] += 4
        count = 0
        for p, q, r in product(a, b, c):
            for z in small:
                covered = (p if z == place else 0) | (q if z == other else 0) | r
                assert all((mask & covered).bit_count() <= lim[z] for mask in hist[z])
            count += 1
        desc = []
        for z in small:
            widths = sorted(
                (m.bit_count() - lim[z] for m in hist[z].elements()), reverse=True
            )
            if z == t:
                widths = widths[13:]
            assert min(widths) > 0
            desc.append(dict(sorted(Counter(widths).items())))
        print(str(t) * 3 + key, "masks", count, "widths", *desc)


if __name__ == "__main__":
    hist = masks()
    for t in small:
        assert audit_small(t) == 22960
        audit(t, hist)
    print("PASS")
