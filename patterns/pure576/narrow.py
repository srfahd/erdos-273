"""Reprice the two locations with 576 on narrow rows of 555D."""

from collections import Counter
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pure576.transfer import (
    adjusted,
    frames,
    combined,
    core,
    here,
    verifier,
    compare,
    shapes,
    audit,
)
from pure576.confirm import decode


def cells():
    for k in ("0102", "0112", "1002", "1010Y", "1011", "1102", "1110Y"):
        for letters in product("EF" if k[0] == "0" else "E", "LS", "LS"):
            yield k, letters


def run():
    assert set(sys.argv[4:]) <= {"--fast", "--paired", "--cross"}
    folder = sys.argv[3]
    assert folder in ("wide", "strip")
    verifier.start(*map(Path, sys.argv[1:3]))
    frames()
    original = core.geometry
    grid = "555D"
    shapes(grid)
    cases = combined(5)
    keys = {"wide": ("3w", "3n", 0), "strip": ("5", "3n", 0)}
    assert set(keys.values()) == {k for k in cases if k[1] == "3n"}
    widths = set()
    seen = Counter()
    margins = []
    tests = special = 0
    try:
        core.geometry = adjusted(grid, cases[keys[folder]])
        for path in sorted((here / folder).glob("*.gz")):
            g, k, flags = decode(path)
            assert g == grid
            assert flags[0] == ("L" if k[0] == "0" else "E")
            for letters in product("EFS", "LS", "LS"):
                if all(
                    a is None or a == b or (a == "L" and b in "EF")
                    for a, b in zip(flags, letters)
                ):
                    seen[k, letters] += 1
            n, d, gap, restored, _, other, _ = compare(grid, path, widths)
            assert gap == restored == other
            print(path.stem, n, d, gap, flush=True)
            assert gap > 0
            margins.append(gap)
            tests += n
            special += d
    finally:
        core.geometry = original
    assert seen == Counter(cells()) and len(seen) == 36
    for job in sorted(widths):
        audit(*job)
    print(
        "cells",
        len(seen),
        "files",
        len(margins),
        "tests",
        tests,
        "double events",
        special,
    )
    print("widths", len(widths), "minimum", min(margins))
    print("PASS")


if __name__ == "__main__":
    run()
