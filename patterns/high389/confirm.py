"""Recompute the 96 high allowances from the localized table and total rows."""

from hashlib import sha256
from itertools import product
from pathlib import Path
from zipfile import ZipFile


def revised(note, update):
    def get(group, item, digest):
        name = "Erdos-273-" + group + "-Sergio-Perez"
        with ZipFile(Path(update) / "packages" / "1-prices" / (name + ".zip")) as f:
            data = f.read(name + "/" + item)
        assert sha256(data).hexdigest() == digest
        return [list(map(int, row.split())) for row in data.splitlines()]

    loc = get(
        "terrace-plus",
        "localized.txt",
        "ad27c56fc982f5d9d0d970405776c548c4614e9928a1cafd365d870a358f542f",
    )
    whole = get(
        "nested-targets",
        "whole61.out",
        "31e529a6fbbb17766d4b9ef3abfdcfefa6eb9f2c3a4d80bc784484dd4e7ac0fa",
    )
    mixed = get(
        "nested-payments",
        "merged.txt",
        "0d28c81aeacf0c244977ed15e6984c19f8c64a963133bc047b061b771f498f74",
    )
    specific = get(
        "nested-targets",
        "specific61.out",
        "cecf1d6e6ab5237d10ac43b9c16caa2bb81bae3cd1f362dfa42fa628a1094b51",
    )
    path = Path(note) / "early" / "early.txt"
    low = [list(map(int, row.split())) for row in path.read_bytes().splitlines()]
    assert loc[0] == [10**16, 120000000, 1155, 2000, 64]
    assert len(loc) == len(low) == 97
    assert all(v[-1][0] == 0 and len(v[-1]) == 97 for v in (whole, mixed, specific))
    assert specific[:-1] == mixed[: len(specific) - 1]
    assert specific[-2][0] == whole[-2][0] == 61
    assert mixed[len(specific) - 1][0] == 67
    assert [sum(a[-1]) for a in (whole, mixed, specific)] == [
        8533141564904,
        7330762953069,
        6495901471560,
    ]
    out = {}
    boxes = product(range(1, 5), range(3), range(2), range(2), range(2))
    for j, box in enumerate(boxes, 1):
        a, b = low[j], loc[j]
        assert tuple(a[:5]) == tuple(b[:5]) == box
        n = a[5] - a[6] + b[5] - b[6]
        gain = whole[-1][j] + mixed[-1][j] - specific[-1][j]
        assert 0 <= gain <= n
        out[box] = n - gain
    assert sum(out.values()) + 64 == 1054126331777381
    return out, 64
