"""Exclude the half of 40 for 420 in the progression of 30."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even280T import check as first

base,cut=first.base,first.cut
prev,cell,position=first.prev,first.cell,first.position
code_for,install=first.code_for,first.install
tags=tuple(f"{q}-01" for q in (0,1,3))


def allowed(tag,m,r,code,u,c):
    if m==280:return r%2==0
    return first.allowed(tag,m,r,code,u,c)


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
