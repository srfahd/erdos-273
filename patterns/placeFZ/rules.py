"""Price one violation at a time with all locations of 198 represented."""

from pathlib import Path

here = Path(__file__).resolve().parent


def cases(cut):
    for m, mask in (
        (210, {210: (0, 3, 5)}),
        (270, {270: (3, 5)}),
        (330, {330: (3, 5)}),
        (126, {126: (0, 3, 5), 210: (1,), 270: (0, 1)}),
    ):
        suffixes = (
            ("0135",) if (here / f"{m}-0135-{cut}.gz").exists() else ("0", "1", "35")
        )
        for suffix in suffixes:
            name = f"{m}-{suffix}-{cut}"
            yield name, {198: tuple(map(int, suffix)), **mask}
