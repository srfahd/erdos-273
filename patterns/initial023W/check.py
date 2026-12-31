"""Parity of 270 and 250 with A missing the quarter of 40."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent))
from try023 import check as first

base, prev, cut = first.base, first.prev, first.cut
tags = ("2700X","2701X","2703X","2500N","2501N","2503L","2503B","2503C")


def code_for(tag):
    assert tag in tags
    code = first.code_for("101-even420q"+tag[3])
    return (*code[:-3], tag[4], *code[-3:])


def allowed(tag, m, r, code, u, c):
    if m == 420:
        return r % 6 in (0,4)
    if m == int(tag[:3]):
        return r % 2 == 1
    if m == 270 and tag[4] in "LBC":
        return r % 6 == (0 if tag[4] == "L" else 4)
    if m == 88:
        return r % 8 == 2*code[-3]
    return prev.allowed(m, r, code[:-4]+code[-2:], u, c)


def position(z, t, j, k, params):
    length, b, counters = first.position(z,t,j,k,params[:3]+params[-3:])
    ninth = {"L":(0,0), "B":(1,0), "C":(1,1)}.get(params[3])
    return length+200*((z,j)==ninth), b, counters


def install():
    base.install()
    base.six.positions = position


if __name__ == "__main__":
    base.verify(here,tags,install,code_for,allowed)
