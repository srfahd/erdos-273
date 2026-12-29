"""Cross the quarter of 88 with 112 at eighth zero when 420 is with 60."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from odd270T import check as prev

n, core, Q = prev.n, prev.core, prev.Q
names = ("0", "1", "2", "3", "0N", "1N", "2N", "3N", "1Y", "0C", "2C", "3C")


def allowed(m, r, code, unused, cut):
    tag = code[7]
    if m == 270:
        return r % 6 == 0
    if m == 112:
        return r % 16 == 0
    if m == 88:
        return r % 8 == 2*int(tag[0])
    if m == 330:
        return (r % 6 == 4) == (len(tag) == 2)
    if m == 198 and len(tag) == 2:
        return (r % 6 == 4) == (tag[-1] != "N")
    if m == 396 and tag[-1] == "C":
        return r % 6 != 4
    return prev.allowed(m, r, (*code[:7], "1"), None, cut)


def physical(z, q, j, caps, params):
    tag = params[0]
    L = 208 + 240*(z == 0) + (40 + 200*z)*(q % 2) + 200*(q % 4 == 1) + 200*(z == 0 and j == 0)
    b = int(q % 2 == 0) + z * (1 + (j % 3 == 0)) + int(q == 0)
    c = 1 + z + int(q % 4 == int(tag[0]))
    count = 1 + z + z*(q % 2)
    assert b + count <= 6
    return prev.cell(z, q, L, b, c, caps, count)


def install():
    prev.install()
    prev.here = here
    core.allowed = allowed
    n.physical = physical


if __name__ == "__main__":
    assert sys.argv[3:] in (["--signed"], ["--fast"])
    assert {q.stem for q in here.glob("*.gz")} == set(names)
    note, update = map(Path, sys.argv[1:3])
    core.tables(note)
    B = core.revised(note, update)
    install()
    print("tag tests margin")
    for tag in names:
        prev.run(tag, B)
