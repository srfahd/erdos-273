"""Test 420 with three retained quarters and 40 among them."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from try023 import check as prev

base, cut, install = prev.base, prev.cut, prev.install
tags = tuple(f"{bits}-{mask}-{q}" for bits in ("101","111")
             for mask in ("012","013") for q in range(4)
             if mask != "012" or q != 2)


def code_for(tag):
    bits, mask, q = tag.split("-")
    code = prev.prev.code_for(bits + "-" + mask + "-0123")
    return code[:-2] + (int(q),) + code[-2:]


def allowed(tag, m, r, code, u, c):
    return prev.allowed(tag[:3] + "-even420q" + tag[-1], m, r, code, u, c)


if __name__ == "__main__":
    base.verify(here, tags, install, code_for, allowed)
