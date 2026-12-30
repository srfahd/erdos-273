"""Compare six placements and two exceptional ninths on quarters 1 and 3."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from first270 import check as single

prev = single.prev
base, b, core, cut, cell, envelope = prev.base, prev.b, prev.core, prev.cut, prev.cell, prev.envelope
first_allowed, first_position = prev.allowed, prev.position
tags = tuple(bits + "-" + tag for bits in ("101", "111") for tag in prev.tags + single.tags)


def code_for(tag):
    bits, _, label = tag.split("-")
    code = base.code_for(bits + "-13-0123")
    return code[:-2] + (int(label),) + code[-2:]


def allowed(m, r, code, u, c):
    if code[-3] in (0, 1):
        return single.allowed(m, r, code, u, c)
    return first_allowed(m, r, code, u, c)


def position(z, q, j, k, params):
    if params[3] in (0, 1):
        return single.position(z, q, j, k, params)
    return first_position(z, q, j, k, params)


def install():
    prev.here = here
    prev.tags = tags
    prev.code_for = code_for
    prev.allowed = allowed
    prev.position = position
    prev.install()


if __name__ == "__main__":
    prev.verify(install)
