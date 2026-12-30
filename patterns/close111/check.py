"""Whole-fibre comparisons with 280, 420, 378 and an unrestricted odd 600."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from close02 import check as previous
halves=previous.halves
from thirds420.check import envelope
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut
tags=tuple(f"z{v}-{q}-99-{d}" for v in ("00","10","11") for q in range(4)
           for d in ((0,1) if (v,q)==("00",3) else (3,)))


def code_for(tag):
    code=prev.code_for("111-02-0123")
    return code[:-2]+tuple(map(int,tag[1:3]+tag[4]+tag[-1]))+code[-2:]


allowed=previous.allowed


def position(z,t,j,k,params):
    L,b,c,n=previous.position(z,t,j,k,params)
    return L,b,c+int(z==1 and j%3==params[6]),n


cell=previous.cell


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
