"""Enumerate the two placements of 66 on each selected grid."""

from itertools import product


def names():
    cases = set()
    for cut in ("333D", "555D", "333T", "555T"):
        for w in "35":
            for bits in map("".join, product("01", repeat=3)):
                if cut.endswith("D"):
                    pattern = "222"
                    free = False
                else:
                    pattern = bits
                    if w == "3":
                        free = bits not in ("101", "111")
                    elif cut == "555T":
                        free = bits[0] != bits[2]
                    else:
                        free = bits in ("100", "110")
                for tag in "J" if free else "IN":
                    cases.add(f"{cut}-{pattern}{w}{tag}")
    assert len(cases) == 54
    return sorted(cases)


def select(here, subset=()):
    expected = names()
    assert sorted(p.stem for p in here.glob("*.gz")) == expected
    assert set(subset) <= set(expected)
    return list(subset) if subset else expected
