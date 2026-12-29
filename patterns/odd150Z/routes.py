"""Resolve a certificate for each geometry. Prices are always recomputed."""

from pathlib import Path

here = Path(__file__).resolve().parent


def vector(cut):
    if cut in ("53X", "550", "551O") or cut.endswith("B"):
        return here.parent / "odd100Z" / ("J-" + cut + ".gz")
    if len(cut) == 4:
        assert cut[:2] in ("33", "55") and cut[-1] in "DOT"
        cut = cut[0] * 3 + "T"
    return here / ("Z-" + cut + ".gz")
