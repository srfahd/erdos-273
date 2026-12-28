"""Whole nested targets through 61 and specific adaptive donors at 67 to 211. No W."""

from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile


def ordinary(folder, module):
    name = "Erdos-273-terrace-plus-Sergio-Perez"
    path = Path(folder) / "packages" / "1-prices" / (name + ".zip")
    with ZipFile(path) as archive:
        high = archive.read(name + "/high.txt")
        profile = archive.read(name + "/profile.txt")
    assert (
        sha256(high).hexdigest()
        == "6ce5ee3a316f768b120a30c76fee81e353b01732e0f66501a414bd776bd958c8"
    )
    assert (
        sha256(profile).hexdigest()
        == "5c7704ddc381cb25acd29f62ce3495320ee683801978a3096e62997f0254d7e0"
    )
    header, *body = [list(map(int, row.split())) for row in high.splitlines()]
    assert header == [10**16, 120000000, 1155, 2000, 281437906704]
    assert [tuple(t[:-2]) for t in body] == module.T
    outer = [a - b for *_, a, b in body]
    assert all(0 <= a <= b for a, b in zip(outer, module.K1))
    header, *body = [list(map(int, row.split())) for row in profile.splitlines()]
    assert header == [10**16, 64]
    assert [i for i, x in body] == list(range(96))
    extra = [x for i, x in body]
    assert min(extra) >= 0 and sum(extra) + 64 == 281437906704
    cells = [x + y + z for x, y, z in zip(module.K0, outer, extra)]
    assert sum(cells) + 64 == 1063494334823794
    return cells, 64


def saving(folder):
    name = "Erdos-273-nested-targets-Sergio-Perez"
    path = Path(folder) / "packages" / "1-prices" / (name + ".zip")
    with ZipFile(path) as archive:
        whole = archive.read(name + "/whole61.out")
        merged = archive.read(name + "/merged61.txt")
    assert (
        sha256(whole).hexdigest()
        == "31e529a6fbbb17766d4b9ef3abfdcfefa6eb9f2c3a4d80bc784484dd4e7ac0fa"
    )
    assert (
        sha256(merged).hexdigest()
        == "0d28c81aeacf0c244977ed15e6984c19f8c64a963133bc047b061b771f498f74"
    )

    def read(data):
        rows = [list(map(int, x.split())) for x in data.splitlines()]
        assert rows[-1][0] == 0
        assert all(len(r) == 97 and min(r) >= 0 for r in rows)
        assert [sum(t) for t in zip(*rows[:-1])][1:] == rows[-1][1:]
        return rows[:-1]

    early, adapted = read(whole), read(merged)
    assert early[-1][0] == 61
    assert [r[0] for r in early] == [r[0] for r in adapted[: len(early)]]
    late = [r for r in adapted if r[0] > 61]
    assert len(late) + len(early) == len(adapted)
    return [sum(t) for t in zip(*(early + late))][1:]


def table(folder, module):
    K, E = ordinary(folder, module)
    d = saving(folder)
    out = [x - y for x, y in zip(K, d)]
    assert len(out) == 96 and min(out) >= 0
    assert sum(out) + E == 1054126331777381
    return out, E
