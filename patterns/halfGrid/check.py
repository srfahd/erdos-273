"""Shortening 70 in the other 33 geometries."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halve70 import check as t

cuts=t.all_cuts[2:]


def source(cut,tag):
    path=here/(cut+"-"+tag+".gz")
    return path if path.is_file() else t.here/(tag+".gz")


@cache
def setup():
    return t.setup()


def compute(job):
    cut,tag=job
    row=t.test(cut,tag,source(cut,tag),setup())
    t.price.cache_clear()
    return row


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    jobs=[(cut,tag) for cut in cuts for tag in t.tags]
    if "--minimum" in sys.argv[5:]:
        data=(here/(sys.argv[3][2:]+".txt")).read_text().splitlines()[1:]
        jobs=[tuple(min(data,key=lambda x:int(x.split()[-1])).split()[:2])]
    print("geometry case tests omissions base credit margin")
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for row in pool.map(compute,jobs):
            print(*row,flush=True)
            assert row[-1]>0
