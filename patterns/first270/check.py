"""Both positions of 270 in the progression of 42 for 111-02-0123."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from place111 import check as prev

base, b, core, cut = prev.base, prev.b, prev.core, prev.cut
tags = ("ninth-0", "ninth-1")
cell, envelope = prev.cell, prev.envelope


def code_for(tag):
    code = base.code_for("111-02-0123")
    return code[:-2] + (int(tag[-1]),) + code[-2:]


def allowed(m, r, code, u, c):
    if m == 250:
        return r % 2 == 0
    if m in (270, 330):
        return r % 6 == 4
    return base.allowed(m, r, code[:-3] + code[-2:], u, c)


def position(z, q, j, k, params):
    length, h, (c, e) = base.position(z, q, j, k, params[:3] + params[-2:])
    assert e == z
    return length + 8 + 200*int(z and j == params[3]), h, c, z


def install():
    prev.here = here
    prev.tags = tags
    prev.code_for = code_for
    prev.position = position
    prev.allowed = allowed
    prev.install()


if __name__ == "__main__":
    prev.verify(install)
