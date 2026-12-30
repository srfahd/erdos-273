"""Whole-fibre comparisons with 280, 420, 378 and an unrestricted odd 600."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from close02 import check as previous

base,prev,core,six=previous.base,previous.prev,previous.core,previous.six
cut=base.cut
tags=tuple(f"z{v}-{q}-99-3-{bits}" for bits in ("101","111")
           for v in ("00","10","11") for q in range(4))


def code_for(tag):
    code=prev.code_for(tag[-3:]+"-13-0123")
    return code[:-2]+tuple(map(int,tag[1:3]+tag[4]))+code[-2:]


install=previous.install
cell=previous.cell
allowed=previous.allowed


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
