"""Rule out an even or missing 270 by region and half of 420 and quarter of 88."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
from thirds420.check import envelope
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut


def stages(v,q):
    if (v,q)==("00",3):
        return ("p250","p330","p198","j0","j1")
    if (v,q)==("11",3):
        return ("p250","p330","p378","k")
    if (v,q) in (("00",0),("10",3),("11",0)):
        return ("p250","p330","h")
    return ("e",)


tags=tuple(f"{v}-{q}-{s}" for v in ("00","01","10","11") for q in (0,1,3)
           for s in stages(v,q))


def code_for(tag):
    vh,q,s=tag.split("-")
    code=prev.code_for("111-023-0123")
    return code[:-2]+tuple(map(int,vh+q))+(s,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    v,h,q,s=code[10:14]
    if m==88:return r%8==2*q
    if m==420:return r%6==4*v and r%4==2*h
    if m==270:return r%2==1
    if s.startswith("p"):
        if m==int(s[1:]):
            return r%2==1 if m==250 else r%6!=4
    elif s!="e":
        if m==250:return r%2==0
        if m==330:return r%6==4
        if m==378 and s=="k":return r%6==4
        if m==198 and s.startswith("j"):return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    v,h,q,s=params[3:7]
    strong=s!="e" and not s.startswith("p")
    L+=8*strong
    b+=int(s=="k" and z==1 and j==k)
    c+=int(t%4==q)+int(z==1 and s.startswith("j") and j%3==int(s[1]))
    n=1+e+(z==v and t%2==h)
    return L,b,c,n,z*strong


def cell(z,caps,a,b,c,n,mark):
    return halves.bound(mark,caps,a,b,c,n,z==1 and base.paired(caps[1]))


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
