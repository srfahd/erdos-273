"""Test parity at 250 when 270 lies in the progression of 30."""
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


tags=tuple(f"{q}-{v}" for q in (0,1,3) for v in ("00","10","11") if (q,v)!=(3,"00"))
tags+=tuple(f"3-00-{t}" for t in (0,1,3))


def code_for(tag):
    code=prev.code_for("111-023-0123")
    return code[:-2]+tuple(map(int,tag.replace("-","").ljust(4,"9")))+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,v,h=code[10:13]
    if m==280:return r%8==2*code[13] if code[13]<4 else r%2==0
    if m==250:return r%2==1
    if m==270:return r%6==0
    if m==420:return r%6==4*v and r%4==2*h
    if m==88:return r%8==2*q
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,v,h=params[3:6]
    L+=200*(z==0 and j==0)
    c+=int(t%4==q)
    n=1+e+int(z==v and t%2==h)+int(t%4==params[6])
    return L,b,c,min(n,6-b)


def install():
    base.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
