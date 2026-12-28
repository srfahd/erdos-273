"""Enumerate the two quarter cases with 270 in the progression of 30."""


def names(here):
    cuts = sorted(p.stem[2:] for p in (here.parent / "case150").glob("G-*.gz"))
    assert len(cuts) == 35
    expect = set()
    for cut in cuts:
        for first in ("1010", "1110"):
            prefix = f"{cut}-{first}"
            if cut == "333T":
                # Eighths 0,1,3 or small parity. Split only 1110 with
                # 112 in eighth 0 by the overlap at 5.
                suffixes = ["10", "30", "80"]
                suffixes += ["00"] if first == "1010" else ["01", "03"]
            elif cut == "333D" and first == "1010":
                suffixes = ["00", "70"]
            elif cut == "555T" and first == "1110":
                suffixes = ["91", "93"]
            else:
                suffixes = ["90"]
            expect.update(prefix + v for v in suffixes)
    assert expect == {p.stem for p in here.glob("*.gz")}
    return cuts
