"""Common digit of 70 and 210 for a proper first mask in 111."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
from share100T.check import bound
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut


def stages(a,q,p):
    if q!=3:return ("x",)
    if a=="013":return ("00","01","11","10e","100","101","102","103")
    if p=="F":return ("00","01","11","100","101","103")
    return ("00","01","10","11")


tags=tuple(f"{a}-{q}-{p}-{s}" for a in ("012","013") for q in range(4)
           if (a,q)!=("012",2) for p in "DFBC" for s in stages(a,q,p))


def code_for(tag):
    a,q,p,s=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),p,s)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,p,s=code[10:13]
    if m==88:return r%8==2*q
    if m==240:return r%6 in (0,4)
    if m==270:return r%6==(0 if p in "DF" else 4)
    if m in (330,378):return r%6==4
    if m==420:
        if s=="x":return r%6 in (0,4)
        return r%6==4*int(s[0]) and r%4==2*int(s[1])
    if len(s)==3:
        if code[-2]==(0,1,2) and m==280:return r%8==2*int(s[2])
        if code[-2]==(0,1,3) and m==112:
            return r%2==1 if s[2]=="e" else r%16==2*int(s[2])
    if m in (250,280):return r%2==0
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,p,s=params[3:6]
    active=z==int(p in "BC") and j==int(p=="C")
    a=L+8+200*active
    keep=t%4 in params[-2]
    loss=int(t%2==1) if z else (1+t%2)*keep
    b+=int(z==1 and j==k)
    c+=int(t%4==q)
    n=1+e+int(s!="x" and z==int(s[0]) and t%2==int(s[1]))
    if len(s)==3:
        if params[-2]==(0,1,2):
            n+=int(t%4==int(s[2]))
        elif s[2]!="e":
            b+=int(t%8==int(s[2]))
    b=min(4,b)
    drop=0
    if active and p=="D" and t%4==1:drop=200
    if active and p=="F" and keep and t%4!=1:drop=40*(1+t%2)
    return a-drop,b,c,min(6-b,n),loss,drop


@cache
def cell(z,caps,a,b,c,n,loss,drop):
    H,F,P,C=bound(z,caps,a,b,c,n,loss)
    if drop:
        assert z==0 and (a,drop) in ((888,200),(608,40),(808,80))
        d=caps[0]
        C+=Q(max(0,a+drop-d)-max(0,a-d),1000-d)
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
