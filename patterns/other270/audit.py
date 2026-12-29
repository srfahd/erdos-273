"""Reconstruct the width multisets and check invariance on the shortened side."""

from collections import Counter
import gzip
import json

import check

if not __debug__:
    raise RuntimeError("Enable assertions")


def grid(cut):
    columns = {
        0: [128] * 81,
        1: [128] * 81,
        3: [48] * 27 + [16] * 27,
        5: [48] * 54,
    }
    for region, count in zip(cut, (9, 3, 1)):
        del columns[int(region)][:count]
    expected = set(check.core.domain("555T")[0][1])
    if len(cut) == 3:
        expected.update((96, 192, 256))
    elif cut.endswith("D"):
        expected.add(256)
    sums = []
    for z, rows in columns.items():
        subtract = 12 * (len(cut) == 4 and z == 8 - int(cut[0]))
        subtract += int(cut.endswith("T") and z >= 3)
        profile = tuple(w - subtract for w in rows)
        actual, labels = check.core.domain(cut)[z]
        assert actual == (profile, 5)
        assert set(labels) == expected
        sums.append(sum(profile))
    assert all(
        check.allowed(256, r, None, None, cut)
        == (not cut.endswith("D") or r % 2 == 0)
        for r in range(16)
    )
    return sums


def run():
    assert set(check.cuts) == {f.stem for f in check.here.glob("*.gz")}
    records = Counter()
    for cut in check.cuts:
        with gzip.open(check.here / (cut + ".gz")) as stream:
            counts = Counter(k[0] for k, v in json.load(stream))
        print(cut, *grid(cut), counts["p"])
        records.update(counts)
    print("records", sorted(records.items()))
    for q in range(8):
        row = {check.prev.widths(0, q, j, kt) for kt in check.prev.orbits for j in range(9)}
        assert len(row) == 1
    sets = []
    for mode in ("fast", "signed"):
        lines = (check.here / (mode + ".txt")).read_text().splitlines()
        assert lines[0] == "cut tests margin" and lines[-1] == "PASS"
        data = [row.split() for row in lines[1:-1]]
        assert tuple(row[0] for row in data) == check.cuts
        assert sum(int(row[1]) for row in data) == records["p"]
        sets.append([int(row[2]) for row in data])
    assert all(0 < a <= b <= a + 3 for a, b in zip(*sets))
    print("minima", *map(min, sets))
    print("PASS")


if __name__ == "__main__":
    run()
