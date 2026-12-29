"""Diagnostic only. Keep the final conditional addresses, reinstate 70 in R0."""

from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from finish101 import check as a
from finish553 import check as b


def main():
    assert sys.argv[3] in ("--fast","--signed")
    if "--paired" in sys.argv[4:]:
        from pairedFast import accel
        accel.install(a.first)
    note,update = map(Path,sys.argv[1:3])
    a.core.tables(note)
    bounds = a.core.revised(note,update)
    a.install()
    a.d.price = lambda req: a.first.price(req[1])
    # In region 0 use the single label at 70, with no second target or 330.
    # In region 1 retain the original two targets and indicator of 330.
    a.six.cell = lambda z,caps,L,h,k,r: a.d.marked(z,caps,L,h,k,0,r)
    print("geometry case tests grouped base credit margin")
    for t in (a,b):
        for tag in t.tags:
            row = t.test(tag,bounds)
            print(t.cut,*row,flush=True)


if __name__=="__main__":
    main()
