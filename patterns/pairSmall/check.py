"""Small positions of 280 and 420 in the progression case 555T."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tryR0 import check as prev

core=prev.core
cut="555T"
tags=tuple(bits+kind for bits in prev.prev.tags for kind in "BRU")


def allowed(m,r,code,u,c,kind):
    if m==126 and kind in "RU":return r%6!=4
    if m==280 and kind in "BU":return r%2==1
    if m==420 and kind in "BR":return r%2==1
    return prev.allowed(m,r,code,u,c)


def verify(tag,cert,bounds):
    core.allowed=lambda *args:allowed(*args,tag[-1])
    return prev.prev.verify(cut,tag[:3],cert,bounds)


def certs():
    data=json.load(gzip.open(here/(cut+".gz")))
    assert set(data)==set(tags)
    return data


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    print("geometry case tests margin")
    data=certs()
    for tag in tags:
        tests,margin=verify(tag,data[tag],bounds)
        print(cut,tag,tests,margin,flush=True)
        assert margin>0
