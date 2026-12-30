"""Exclude even or absent 250 with the two surviving proper sets of 150."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut
cell=halves.cell

tags=tuple(f"{a}-{q}-{p}" for a in ("012","013") for q in range(4)
           if a!="012" or q!=2 for p in (("x",) if q==1 else ("0","1")))


def code_for(tag):
    a,q,p=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),9 if p=="x" else int(p))+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==88:return r%8==2*code[10]
    if m==250:return r%2==1
    if m==280:return r%2==0
    if m==270 and code[11]<2:return r%6==4*code[11]
    if m in (270,420):return r%6 in (0,4)
    if m==378:return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    y,w=(0,9) if z==0 else k
    L+=200*int(z==params[4] and j==y)
    return L,b+int(z==1 and j==w),c+int(t%4==params[3]),1+e


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((six.Q(),)*4,)*2,{}, {},six.Q()
    cases=((9,0),(9,1),(9,2))
    if z==0:
        cases=(9,)
    elif code[11]==1:
        cases=tuple((y,w) for y in (0,1) for w in (0,1,2,y+3))
    rows=[six.one(z,l,u,caps,code[7:],k) for k in cases]
    assert all(row[0]==rows[0][0] for row in rows)
    bands=rows[0][0]
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
