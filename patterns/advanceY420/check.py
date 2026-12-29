"""Refine trial E with the addresses of 198, 330, 396 and 112 fixed."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from product420 import check as p

core, n, trial = p.core, p.n, p.trial
base = (*p.base[:-1], 1)
names = ("378", "462", "N112", "N336", "N88")


def allowed(m, r, code, unused, cut):
    if not trial.allowed(m, r, base, None, cut):
        return False
    tag = code[7]
    z = r % 3 + 3 * (r % 2)
    if m in (330, 396):
        return z == 1
    if m == 112:
        if tag == "N112":
            return r % 4 == 2
        if tag == "N88":
            return r % 4 == 0
        return r % 2 == 0
    if tag in ("378", "462"):
        return m != int(tag) or z != 1
    if m in (378, 462):
        return z == 1
    if tag == "N112":
        return True
    if m == 270:
        return z == 0
    if m == 336:
        return (z == 1) == (tag == "N88")
    if tag == "N88" and m == 88:
        return r % 4 == 2
    return True


def lengths(z, q, j, tag, k):
    L, b, c = p.lengths(z, q, j, "Xb", k)
    if tag.startswith("N"):
        b += int(z == 1 and j == k)
    if tag in ("N336", "N88"):
        L += 200 * int(z == 0 and j == 0)
    return L, b, c


def physical(z, q, j, caps, params):
    tag, k, union = params
    return p.cell(z, q % 2 == 0, *lengths(z, q, j, tag, k), caps, union, True, q % 4 == 1)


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
