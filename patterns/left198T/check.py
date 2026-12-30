"""Locating 198 when 270 lies with 30."""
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


def cell(z,caps,a,b,c,n,mark):
    return halves.bound(mark,caps,a,b,c,n,z==1 and base.paired(caps[1]))


def stages(q,v):
    if q==0 and v=="00":return ("p","a","b")
    if q==0 and v=="11":return ("p","k")
    if q==0 or (q,v)==(3,"00"):return ("h",)
    return ("e",)


tags=tuple(f"{q}-{v}-{s}" for q in (0,1,3) for v in ("00","10","11")
           for s in stages(q,v))


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+tuple(map(int,tag[:4].replace("-","")))+(tag[-1],)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,v,h=code[10:13]
    if m==280:return r%2==0
    if m==250:return r%2==0
    if m==198:return r%6!=4
    if m==330:return r%6==4
    if m==378 and tag[-1]=="p":return r%6!=4
    if m==378 and tag[-1] in "kab":return r%6==4
    if m==112 and tag[-1] in "ab":return (r%8==0)==(tag[-1]=="a")
    if m==270:return r%6==0
    if m==420:return r%6==4*v and r%4==2*h
    if m==88:return r%8==2*q
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,v,h=params[3:6]
    L+=8+200*(z==0 and j==0)
    c+=int(t%4==q)
    n=1+e+int(z==v and t%2==h)
    s=params[6]
    b+=int(s in "kab" and z==1 and j==k)
    return L,b,c,n,z*(s!="e")


def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
