"""Two orientations, two first supports straddling the halves and eight comparisons."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from anchor02 import check as packed
from place13 import check as prev

base, b, core, cut, cell, position = prev.base, prev.b, prev.core, prev.cut, prev.cell, prev.position
install = prev.install
tags = tuple(tag[:3] + "-" + mask + tag[3:] for mask in ("01","03") for tag in prev.tags)


def code_for(tag):
    bits, mask, _, label = tag.split("-")
    code = base.code_for(bits + "-" + mask + "-0123")
    return code[:-2] + (int(label),) + code[-2:]


allowed = prev.allowed

def rule(tag, m, r, code, u, c):
    return prev.allowed(m, r, code, u, c)


if __name__ == "__main__":
    packed.verify(here, tags, install, code_for, rule)
