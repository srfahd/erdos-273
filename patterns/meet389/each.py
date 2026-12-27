"""Private points in both odd regions for all pairs matching (6,10)."""

from check import Inside, core, prices, update, here, free, fits
import json, gzip, itertools


def run():
    assert update is not None
    core.K, core.E = prices.table(update, core)
    P = free(6, 10)
    r = Inside(6, 10, 0)
    assert r.X.tags[0] == r.X.tags[1]
    forest = json.load(gzip.open(here / "each.json.gz"))
    assert set(forest) == {"10", "13", "3", "5"}
    base = json.load(gzip.open(here / "cert.json.gz"))["6-10-0"]
    assert set(base) == {"0", "3"}
    forest.update({"0" + p: v for p, v in base.items()})
    records = []
    for path in sorted(forest):
        fixed = {10: 0, 28: 3, 40: 0}
        fixed.update(zip((30, 22), map(int, path)))
        result = r.test(forest[path], fixed)
        assert result[2] > 0
        print(path, *result)
        records.append(result)
    print(
        "tests",
        sum(x for x, y, z in records),
        "shape terms",
        sum(y for x, y, z in records),
        "minimum",
        min(z for x, y, z in records),
    )
    hits = []
    for a, b in itertools.product(range(36), range(72)):
        Q = free(a, b)
        expected = (
            a % 6 in (0, 1, 2, 4)
            and a % 12 != 10
            and b % 6 in (0, 1, 2, 4)
            and b % 24 != 22
            and not (a in (6, 30) and (a + b) % 36 == 0)
        )
        assert expected == fits(P, Q)
        if expected:
            assert all(Q[z] == P[z] for z in (3, 4, 5))
            hits.append((a, b))
    assert len(hits) == 941 and sum(a % 2 == 0 for a, b in hits) == 671
    print("matching pairs", len(hits))
    print("PASS")


if __name__ == "__main__":
    run()
