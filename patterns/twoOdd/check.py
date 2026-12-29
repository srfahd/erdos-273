"""Simultaneous small 250 and 420."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from both250 import check as ordinary

pair=ordinary.prev
core=ordinary.core
cut=pair.cut
tags=ordinary.tags+tuple(t for t in pair.tags if t not in ordinary.tags)
active=None


def allowed(m,r,code,u,c):
    if m==420:return r%2==1
    if m==280:return True
    return pair.allowed(m,r,code,u,c)


def install(tag):
    global active
    if active==(tag in ordinary.tags):return
    active=tag in ordinary.tags
    if tag in ordinary.tags:
        ordinary.install()
    else:
        pair.install()
    core.allowed=allowed


def verify(tag,cert,bounds):
    install(tag)
    if tag in ordinary.tags:
        tests,margin=ordinary.verify(tag,cert,bounds)
        return tests,0,margin
    return pair.verify(tag,cert,bounds)


def certs():
    data=json.load(gzip.open(here/(cut+".gz")))
    assert set(data)==set(tags)
    return data


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    print("geometry case tests grouped margin")
    data=certs()
    for tag in tags:
        if "--minimum" in sys.argv and tag not in ("1004","1011"):continue
        row=verify(tag,data[tag],bounds)
        print(cut,tag,*row,flush=True)
        assert row[-1]>0
