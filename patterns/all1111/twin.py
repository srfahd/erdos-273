"""Positions of 180 on the other D grid, with 112 in the half of 28."""

from pathlib import Path
from itertools import product
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from all1111.confirm import (
    core,
    verifier,
    Fixed,
    finish,
    partition,
    shapes,
    digits,
    audit,
    leaves,
    compare,
)
from g333.confirm import Hit

root = Path(__file__).resolve().parents[1]
here = root / "all1111" / "twin"


def plan(flags):
    ref = "ELL" if flags[1] == "L" else "ESL"
    for b, suffix, code in leaves():
        if code in ("010", "100", "101"):
            path = root / "double1111" / "551D" / f"{ref}-{code[:2]}.gz"
            yield code, "plain", path, b, suffix
        elif code in ("SN", "SY"):
            path = here / f"{flags}-{code}.gz"
            if code == "SN" and flags != "ELL":
                path = root / "double1111" / "551D" / f"{ref}-SN.gz"
            yield code, "plain", path, b, suffix
        else:
            assert code in ("000", "110", "111")
            path = here / f"{flags}-J{code[:2]}.gz"
            yield code, "H", path, Hit(-1, *map(int, code)), suffix
            yield code, "J", path, b, suffix
            if code == "000" and flags[-1] == "L":
                yield code, "same", path, b, suffix
            else:
                yield code, "G", here / f"{flags}-G{code[:2]}.gz", b, suffix


def run():
    assert set(sys.argv[3:]) <= {"--fast", "--paired", "--cross"}
    assert core is finish.core
    partition()
    digits()
    verifier.start(*map(Path, sys.argv[1:3]))
    shapes("555D")
    gaps = []
    widths = set(), set()
    files = set()
    for a, b in product("LS", repeat=2):
        flags = "E" + a + b
        for code, mode, path, pos, suffix in plan(flags):
            res = compare("555D", flags, path, widths, pos, suffix, mode)
            files.add(path)
            print(flags, code, mode, path.stem, *res, flush=True)
            gaps.append(res)
    for job in widths[1]:
        audit(*job)
    assert not widths[0]
    assert len(gaps) == 56 and {p for p in files if p.parent == here} == set(
        here.glob("*.gz")
    )
    print(
        "files",
        len(files),
        "comparisons",
        len(gaps),
        "tests",
        sum(t for m, t, d in gaps),
        "double events",
        sum(d for m, t, d in gaps),
    )
    print("sets of widths", len(widths[1]), "minimum", min(m for m, t, d in gaps))
    print("PASS")


if __name__ == "__main__":
    run()
