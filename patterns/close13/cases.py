"""Case coverage and reduced lower bounds for the two exclusions of A=13."""
from fractions import Fraction
from itertools import product
from pathlib import Path
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
orientations = ("101", "111")


def enumerate_cases():
    place = {f"{bits}-omit-{m}" for bits in orientations
             for m in (250, 270, 378, 330, 198, 396)}
    place.update(f"{bits}-ninth-{i}" for bits in orientations for i in (0, 1))
    # Before fixing the quarter of 280, the quarter of 88 can be 0, 1 or 3.
    quarters = {0 if r == 2 else r for r in range(4)}
    parity = set()
    for bits, special in (("101", 462), ("111", 112)):
        parity.update(f"{bits}-{m}-4" for m in (240, 280, 336, 420, special))
    for bits, m in (("101", 112), ("101", 600), ("111", 462)):
        parity.update(f"{bits}-{m}-{r}" for r in quarters)
    halves = {f"{bits}-{test}" for bits in orientations for test in ("q1", "q3", "r01")}
    halves.update(f"111-e{r}" for r in quarters)

    final = set()
    for bits, q, v, h, r in product(orientations, (0, 2), range(2), range(2), range(4)):
        if (v, h) == (0, 1):
            continue
        # Put 280 in quarter zero, acting on 88 by the same permutation.
        if q == 2 and r in (0, 2):
            r = 2 - r
        final.add(f"z{v}{h}-{r}-99-3-{bits}")
    return {"place13": place, "parity13": parity, "halves13": halves, "close13": final}


def reduced(tag, cert):
    _, quarter, _, _, bits = tag.split("-")
    r = int(quarter)
    mass = Fraction()
    weight = 0
    for key, w in cert:
        if key[0] != "p":
            continue
        _, z, level, u, d, e, f, order = key
        weight += w
        ts = range(u, 16, 2**(level - 1))
        if bits == "111" and z == 0:
            # At quarter 1 and ninth zero, the singleton sum at 5 is 1.088.
            count = sum(t % 4 == 1 for t in ts)
            mass += Fraction(w * 88 * count, 864 * (1000 - d))
        elif bits == "101" and z == 1:
            # Use only the third of 126, in the quarter of 88. At 7 retain
            # 42, 126 and possibly 28. Ignore 378 and every mark at 7.
            count = 3 * sum(t % 4 == r for t in ts)
            columns = 2 + int(r % 2 == 0)
            B = Fraction(max(0, 1000 * columns - 7 * e), 7 * (1000 - e))
            # At 11 retain 22, 66, 88. The mark at 330 adds one more column.
            F = Fraction(max(0, 4000 - 11 * f) - max(0, 3000 - 11 * f),
                         11 * (1000 - f))
            v = Fraction(200, 1000 - d)
            mass += w * count * B * v * F / 864
    return mass * 10**15 // weight


def read(folder, tags, mode):
    header, *rows = (root / folder / (mode + ".txt")).read_text().splitlines()
    assert header == "case tests grouped base credit margin"
    data = {}
    for row in rows:
        tag, n, g, b, c, m = row.split()
        assert tag not in data and 0 < int(n) and 0 <= int(g) <= int(n)
        assert int(b) + int(c) == int(m) > 0 and int(c) >= 0
        data[tag] = int(n), int(g), int(b), int(c)
    assert set(data) == tags
    return data


def run():
    groups = enumerate_cases()
    with gzip.open(root / "close13/weights.gz") as stream:
        _, weights = json.load(stream)
    assert set(weights) == groups["close13"]
    extra = {tag: reduced(tag, cert) for tag, cert in weights.items()}
    print("table comparisons tests grouped reduced-fast reduced-signed")
    count = tests = paired = 0
    by_orientation = {bits: [] for bits in orientations}
    for folder, tags in groups.items():
        minima = []
        for mode in ("fast", "signed"):
            data = read(folder, tags, mode)
            totals = {tag: row[:2] for tag, row in data.items()}
            if mode == "fast":
                saved = totals
            assert totals == saved
            margins = {}
            for tag, (n, g, b, c) in data.items():
                gain = extra[tag] if folder == "close13" else 0
                assert 0 <= gain <= c and b + gain > 0
                margins[tag] = b + gain
            minima.append(min(margins.values()))
            if folder == "close13":
                for bits in orientations:
                    by_orientation[bits].append(min(v for k, v in margins.items()
                                                    if k.endswith(bits)))
        n, g = map(sum, zip(*saved.values()))
        print(folder, len(tags), n, g, *minima)
        count += len(tags)
        tests += n
        paired += g
    print("total", len(groups), count, tests, paired)
    for bits in orientations:
        print("close13", bits, "reduced minima", *by_orientation[bits])
    print("PASS")


if __name__ == "__main__":
    run()
