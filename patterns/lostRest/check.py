"""The remaining twelve geometries with one to four deleted rows."""

from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from lostBO import check as base

prev,first,core = base.prev,base.first,base.core
geometry,allowed,positions = base.geometry,base.allowed,base.positions
code_for,envelope,verify = base.code_for,base.envelope,base.verify
cuts = ("0S","00","01","1S","10","11","330","550","331T","331D","551T","551D")
tags = base.tags
minimum = ("330","bQ2")


@cache
def manifest():
    rows = [s.split() for s in (here/"weights.txt").read_text().splitlines()]
    assert [(x,y) for x,y,_ in rows]==[(c,t) for c in cuts for t in tags]
    files = {(c,t):here.parent/path for c,t,path in rows}
    assert {p for p in files.values() if p.parent==here}==set(here.glob("*.gz"))
    return files


def source(cut,tag):
    return manifest()[cut,tag]


@cache
def setup():
    if "--paired" in sys.argv[5:]:
        from pairedFast import accel
        accel.install(first)
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    return core.revised(note,update)


def test(pair):
    bounds = setup()
    with gzip.open(source(*pair)) as stream:
        cert = json.load(stream)
    result = verify(*pair,cert,bounds)
    first.price.cache_clear()
    return (*pair,*result)


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    jobs = list(manifest())
    if "--minimum" in sys.argv[5:]:
        jobs = [minimum]
    print("cut case tests grouped base credit margin")
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for row in pool.map(test,jobs):
            print(*row,flush=True)
            assert row[-1]>0
