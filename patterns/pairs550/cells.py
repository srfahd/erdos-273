"""Cells left to the supplementary comparisons in five six-coordinate assignments."""

from itertools import product


def residual(grid):
    out = {("1010Y", "E" + u + v) for u, v in product("LS", repeat=2)}
    out.update(("1111", "E" + u + "L") for u in "LS")
    if grid == "550T":
        out.update(("1102", "E" + u + "L") for u in "LS")
        out.update(("1110Y", "E" + u + v) for u, v in product("LS", repeat=2))
    if grid in ("331D", "553D", "335D"):
        out.add(("1110Y", "ESL"))
    if grid == "331D":
        out.add(("1111", "ESS"))
    return out
