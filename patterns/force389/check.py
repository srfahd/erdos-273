"""Initial assignments in case 389 under the original ridge-four profile."""

from pathlib import Path
from itertools import product
import sys, gzip, json

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from choice389.check import Replay, prices, core, update, free, Check, rows
from halves339 import check as H

seq = (30, 42, 22, 60, 66, 70, 88)


def coverage(whole, half):
    assert set(whole) == {
        "3",
        "5",
        "03",
        "05",
        "000",
        "003",
        "013",
        "0103",
        "0105",
        "01000",
        "01003",
        "01005",
        "010013",
        "0100103",
    }
    assert set(half) == {
        "0101-00",
        "0101-01",
        "0101-10",
        "01010-11",
        "01011-11",
        "01013-11",
        "01015-11",
    }
    count = 0
    used = set()
    for c in product("035", "0135", "03", "0135", "0135", "03", "03"):
        path = "".join(c)
        for bits in ("00", "01", "10", "11"):
            keys = [key for key in whole if path.startswith(key)]
            keys += [
                key
                for key in half
                if path.startswith(key.split("-")[0]) and bits == key.split("-")[1]
            ]
            if path == "0100100":
                assert not keys
                continue
            assert len(keys) == 1
            count += 1
            used.update(keys)
    assert used == set(whole) | set(half)
    print("covered", count, "of", count + 4)


def run():
    assert update is not None
    H.K, H.E = core.K, core.E = prices.table(update, core)
    whole = json.load(gzip.open(here / "whole.json.gz"))
    half = json.load(gzip.open(here / "half.json.gz"))
    coverage(whole, half)
    r = Replay(10, 34)
    stats = []
    for path, cert in sorted(whole.items()):
        fixed = {10: 0, 28: 0, 40: 0, **dict(zip(seq, map(int, path)))}
        result = r.test(cert, fixed)
        print(path, *result, flush=True)
        stats.append(result)
    print(
        "whole",
        len(stats),
        sum(x[0] for x in stats),
        sum(x[1] for x in stats),
        min(x[2] for x in stats),
    )
    U = free(10, 34)
    groups = rows.enumerate_labels()
    for m in (36, 72):
        del groups[0][0][m]
    data = [
        Check(A, groups)
        for A in [U]
        + [rows.Domain([x for x in U if x // 2 % 2 == s], U.I, U.J) for s in (0, 1)]
    ]
    assert data[0].ms == [24, 24, 0, 6, 0, 5] and all(
        x.ms[:2] == [12, 12] for x in data[1:]
    )
    stats = []
    for key, cert in sorted(half.items()):
        path, bits = key.split("-")
        labels = dict(zip(seq, map(int, path)))
        assert labels[60] == 1
        binary = {28: 0, 40: int(bits[0]), 60: int(bits[1])}
        assert cert and all(r[0] in ("p", "H", "d0", "d1") for r, v in cert)
        v = H.verify(cert, labels, binary, data=data, forced=())
        assert v > 0
        n = sum(k[0] == "p" for k, t in cert)
        result = n, len(cert) - n, v * 10**15 // 1
        stats.append(result)
        print(key, *result, flush=True)
    print(
        "half",
        len(stats),
        sum(x[0] for x in stats),
        sum(x[1] for x in stats),
        min(x[2] for x in stats),
    )
    print("PASS")


if __name__ == "__main__":
    run()
