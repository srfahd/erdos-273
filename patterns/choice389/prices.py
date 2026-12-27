"""Read the ordinary localized cell allowances from Perez's 27 December update."""

from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile


def table(folder, module):
    name = "Erdos-273-ridge-four-Sergio-Perez"
    path = Path(folder) / "packages" / "1-prices" / (name + ".zip")
    with ZipFile(path) as archive:
        high = archive.read(name + "/high.txt")
        profile = archive.read(name + "/profile.txt")
    assert (
        sha256(high).hexdigest()
        == "eb0a77a55721dbf3c83631fe9f6485ac009522b29179aab7bc4f238d7571aafd"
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
    assert sum(cells) + 64 == 1063892636665223
    return cells, 64
