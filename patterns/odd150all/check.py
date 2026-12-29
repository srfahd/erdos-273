"""One marked event for 70, small 150 and large 210."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even210 import check as prev

core=prev.core
tags=prev.tags
cuts=prev.cuts


def allowed(m,r,code,u,c):
    if m==150:return r%2==1
    if m==210:return r%6 in (0,4)
    return prev.allowed(m,r,code,u,c)


core.allowed=allowed


def certs(cut):
    inherited=json.load(gzip.open(prev.source(cut)))
    local=json.load(gzip.open(here/(cut+".gz")))
    assert set(inherited)==set(tags) and local and set(local)<=set(tags)
    return inherited|local


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    assert {p.stem for p in here.glob("*.gz")}==set(cuts)
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    print("geometry case tests margin")
    for cut in cuts:
        data=certs(cut)
        for tag in tags:
            tests,margin=prev.verify(cut,tag,data[tag],bounds)
            print(cut,tag,tests,margin,flush=True)
            assert margin>0
