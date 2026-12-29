"""Assign an absent 198 to a small region, splitting 396 only when needed."""

from pathlib import Path

here = Path(__file__).resolve().parent


def cases(cut):
    both = (0, 1)
    fixed = {126: (1,), 210: (1,), 270: both, 330: both, 198: (3, 5)}
    names = ("0135",) if (here / f"0135-{cut}.gz").exists() else ("0", "1", "35")
    for suffix in names:
        yield f"{suffix}-{cut}", {**fixed, 396: tuple(map(int, suffix))}
