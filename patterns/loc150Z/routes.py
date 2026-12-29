"""Vectors selected by geometry and the parity of 250."""

from pathlib import Path

here = Path(__file__).resolve().parent


def vector(cut, tag):
    if tag == "E":
        if cut in ("331T", "333D", "333O", "335D", "335O", "335T"):
            cut = "333T"
        elif cut in ("551T", "553T"):
            cut = "555T"
    return here / f"{tag}-{cut}.gz"


def groups(cut):
    for parity, digit in (("E", 3), ("O", 0)):
        tags = (
            [parity]
            if vector(cut, parity).exists()
            else [parity + x for x in ("0", "1", "35")]
        )
        for tag in tags:
            path = vector(cut, tag)
            assert path.is_file(), path
            yield tag, digit, tuple(map(int, tag[1:] or "0135")), path
