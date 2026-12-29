"""Seven address comparisons in each of 333D, 335T and 335D."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from end333T import check as prev

cuts = ("333D","335T","335D")
tags = ("S","H1","H3","Q0","Q1","Q2","Q3")
core = prev.core


@cache
def setup():
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    prev.install()
    return core.revised(note,update)


def test(name):
    cut,tag = name[:4],name[4:]
    bounds = setup()
    # The large-region tables used by the depth-four shortcut are identical.
    assert all(core.domain(cut)[z][0]==core.domain("333T")[z][0] for z in (0,1))
    row = prev.test(here/(name+".gz"),prev.code_for(tag),cut,bounds)
    return (cut,tag,*row)


if __name__=="__main__":
    assert sys.argv[3] in ("--signed","--fast")
    names = [c+t for c in cuts for t in tags]
    assert set(names)=={p.stem for p in here.glob("*.gz")}
    print("cut case tests grouped base credit margin")
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for row in pool.map(test,names):
            print(*row,flush=True)
            assert row[-1]>0
