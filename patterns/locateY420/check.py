"""Refine trial E with the address of 198 in region 1, without fixing 270."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from product420 import check as p

core, n, trial = p.core, p.n, p.trial
base = (*p.base[:-1], 1)
names = ("330", "396", "112", "378", "462", "336", "H", "88", "N0q", "N2q")


def allowed(m, r, code, unused, cut):
    if not trial.allowed(m, r, base, None, cut):
        return False
    tag = code[7]
    z = r % 3 + 3 * (r % 2)
    if tag == "330":
        return m != 330 or z != 1
    if m == 330:
        return z == 1
    if tag == "396":
        return m != 396 or z == 0
    if tag == "112":
        return m != 112 or r % 2 == 1
    if m == 396:
        return z >= 3
    if tag in ("378", "462", "336"):
        return m != int(tag) or z != 1
    if m in (378, 462, 336):
        return z == 1
    if m == 112:
        if tag == "H":
            return r % 4 == 2
        return r % 16 == 0 if tag.startswith("N") else r % 2 == 0
    if m == 88:
        if tag == "88":
            return r % 4 == 2
        if tag.startswith("N"):
            return r % 8 == 2 * int(tag[1])
    return True


def physical(z, q, j, caps, params):
    tag, k, union = params
    return p.cell(z, q % 2 == 0, *p.lengths(z, q, j, tag, k), caps, union, tag != "330", q % 4 == 1)


def install():
    p.here = here
    p.install()
    n.physical = physical
    core.allowed = allowed


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("case tests union active base credit total")
    for tag in names:
        p.run(tag, B)
