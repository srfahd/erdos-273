"""All quarter and ninth placements with 210 in R0."""

from itertools import product


def names(here):
    cuts = sorted(p.stem[2:] for p in (here.parent / "case150").glob("G-*.gz"))
    assert len(cuts) == 35
    cases = {
        s + j
        for s in map("".join, product("01", repeat=3))
        for j in ("013" if s in ("111", "101") else "2")
    }
    assert len(cases) == 12
    expect = {f"{cut}-{case}" for cut in cuts for case in cases}
    assert expect == {f.stem for f in here.glob("*.gz")}
    return cuts
