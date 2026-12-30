"""A class at 336 in one of the two regions for proper first witness sets."""
from fractions import Fraction as Q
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
tags=tuple(f"{a}-{q}-{p}" for a in ("012","013") for q in range(4)
           if a!="012" or q!=2 for p in "UDFBC")


def code_for(tag):
    a,q,p=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),p)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==88:return r%8==2*code[10]
    if m in (250,280):return r%2==0
    if m==336:return r%6 not in (0,4)
    if m in (240,420):return r%6 in (0,4)
    if m==378:return r%6==4
    if m==330:return r%6==(0 if code[11]=="U" else 4)
    if m==270 and code[11]=="U":return r%6 in (0,4)
    if m==270:return r%6==(0 if code[11] in "DF" else 4)
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,p=params[3:5]
    hit=p!="U" and z==int(p in "BC") and j==int(p=="C")
    a=L+8+200*hit
    b+=int(z==1 and j==k)
    c+=int(t%4==q)
    s=0
    if hit and p=="D" and t%4==1:
        s=200
    if hit and p=="F" and t%4!=1:
        s=40*(t%4 in params[-2])+40*(t%4==3)
    return a-s,b,c,1+e,s,int(z==1 and p!="U")


@cache
def raw(z,caps,a,b,c,n,mark):
    return halves.bound(mark,caps,a,b,c,n,z==1 and base.paired(caps[1]))


@cache
def cell(z,caps,a,b,c,n,s,mark):
    H,F,P,C=raw(z,caps,a,b,c,n,mark)
    d=caps[0]
    if s:
        assert z==0 and (a,s) in ((888,200),(608,40),(808,80),(808,40))
        C+=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    if a>800:
        assert z==0 and a in (808,848,888,1088) and n==1 and b==0
        if a>=1000:
            return H,(Q(),)*8,Q(),C
        P*=Q(1000-a,200)
    return H,F,P,C


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=(0,1,2,3+int(code[11]=="C")) if code[11] in "BC" else (0,1,2)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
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
