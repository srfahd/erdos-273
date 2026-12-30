"""Contradict agreement of 270 and 100 with the two simultaneous thirds."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same100T import check as first
base,cut=first.base,first.cut
prev,six=first.prev,first.six
cell=first.cell
tags=("000A","000B","001A","001B","001C","010","011","300","301","310",
      "311AE","311AR","311B","311C")

def code_for(tag):
    code=first.code_for(tag[0])
    role=" ABC".index(tag[3]) if len(tag)>3 else 0
    return code[:-2]+tuple(map(int,tag[1:3]))+(int(tag.startswith("311")),role,int(tag.endswith("R")))+code[-2:]

def allowed(tag,m,r,code,u,c):
    if m==396:return r%6==4 and r%4==2*int(tag[1])
    if m==280 and tag.startswith("311"):return r%8==0
    if m==180 and tag=="311AE":return r%2==1
    if m==180 and tag=="311AR":return r%12==0
    return first.allowed(tag,m,r,code[:13]+code[-2:],u,c)

def position(z,t,j,k,params):
    a,b,c,n,shared=first.position(z,t,j,k%81,params[:6]+params[-2:])
    if z==1 and j%3==k//81:c+=1+int(t%2==params[6])
    if params[8] and t%4==0:n+=1
    if params[10] and z==0 and t%2==0 and j%3==0:a+=200
    return a,b,c,min(n,6-b),shared

def representatives(code):
    h,other,mark,role=code[13:17]
    if role==1:return (81*other,81*other+3)
    if role>=2:return (81*(other+(role==3))+9,)
    return tuple(81*d+k for d in ((1,2) if other else (0,)) for k in (0,3,9))

@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    ks=representatives(code)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)

def install():
    first.install()
    six.positions=position
    prev.b.envelope=envelope

if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
