"""A third and a disjoint ninth of singleton columns."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from union198T import check as first
base,cut=first.base,first.cut
core,six=first.core,first.six
position,cell=first.position,first.cell
from functools import cache
from fractions import Fraction as Q
code_for,allowed=first.prev.code_for,first.prev.allowed
tags=("0","1","3")

def selector(tag,z,l,u):
    if z==1:return 126,378,6

pairs=(1,10,11,13)

@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    rows=[base.six.one(z,l,u,caps,code[7:],k) for k in (pairs if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    first.install()
    base.prev.b.envelope=envelope

if __name__=="__main__":
    first.verify(here,tags,install,code_for,allowed,selector)
