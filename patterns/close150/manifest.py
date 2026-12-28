"""Exhaustion of the remaining P cases."""

from itertools import product


def names(here):
    cuts = sorted(p.stem[2:] for p in (here.parent / "case150").glob("H-*.gz"))
    assert len(cuts) == 27
    cases = {s + "2" for s in map("".join, product("01", repeat=3)) if s != "111"}
    cases |= {"1110", "1111"}
    expect = {f"{cut}-{case}" for cut in cuts for case in cases}
    assert expect == {f.stem for f in here.glob("*.gz")}
    return cuts
