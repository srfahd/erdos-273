"""Y0 in 555T. The address of 336 relative to 112 and 88."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from advanceY420 import check as prev

p, core, n = prev.p, prev.core, prev.n
names = tuple("N" + e + i for i in "a01234" for e in "02")


def allowed(m, r, code, unused, cut):
    _, e, i = code[7]
    if m == 112:
        return r % 16 == 0
    if m == 88:
        return r % 8 == 2 * int(e)
    if m == 270:
        return r % 6 == 0
    if m == 396:
        return r % 6 == 4 and (r % 4 == 2) == (i == "a")
    if m == 336:
        return r % 6 == 4 and (i == "a" or r % 16 == 2 * int(i))
    if m in (330, 378, 462):
        return r % 6 == 4
    return prev.trial.allowed(m, r, prev.base, None, cut)


def physical(z, q, j, caps, params):
    tag, k, union = params
    L, b, c = p.lengths(z, q, j, tag, k)
    L += 200 * int(z == 0 and j == 0)
    b += int(z == 1 and tag[2] != "a" and q == int(tag[2]))
    return p.cell(z, q % 2 == 0, L, b, c, caps, union, True, q % 4 == 1)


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
