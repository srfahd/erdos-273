"""Two more necessary placements with 280 on quarter zero."""
from pathlib import Path
from functools import cache
from fractions import Fraction as Q
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from half280T import check as first
base,cut=first.base,first.cut
prev,cell=first.prev,first.cell
tags=tuple(f"{q}-{v}-{m}" for q in range(4) for v in ("00","10","11")
           for m in (462,336))
extra={"2-00-336","0-00-336","3-00-336","3-11-336"}
pairs=first.pairs


def code_for(tag):
    code=first.code_for(tag[:5]+"0")
    return code[:-2]+(tag in extra,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==int(tag[5:]):return r%6!=4
    if m==462:return r%6==4
    return first.allowed(tag[:5]+"0",m,r,code[:14]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n,mark=first.position(z,t,j,k%81,params[:7]+params[-2:])
    c+=int(z==1 and params[7] and j%3==k//81)
    return L,b,c,n,mark


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=tuple(81*d+k for d in range(3) for k in pairs) if code[14] else pairs
    rows=[base.six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    first.install()
    base.six.positions=position
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
