"""Recomputed prices and weights for 111 with 250 on the large parity in 553T."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from close270 import check as d

core, first, prev, tags = d.core,d.first,d.prev,d.tags
cell,marked,request,price = d.cell,d.marked,d.request,d.price
code_for,allowed,position,install = d.code_for,d.allowed,d.position,d.install
cut="553T"


def source(tag):
    return here/d.source(tag).name


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(first)
    assert {source(tag) for tag in tags}==set(here.glob("*.gz"))
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests grouped margin")
    for tag in tags:
        row=d.test(tag,bounds,cut,source(tag))
        print(*row,flush=True)
        assert row[-1]>0
