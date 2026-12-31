"""Locate 198 using a mark at 11 from 330 and the normalized ninth of 270."""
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
from left198T.check import cell


tags=("1N","3N","0L","0B","0C")


def code_for(tag):
    assert tag in tags
    code=prev.code_for("101-023-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==250:return r%2==0
    if m==270:
        if tag[1]=="N":return r%6 in (0,4)
        return r%6==(0 if tag[1]=="L" else 4)
    if m==280:return r%2==0
    if m==330:return r%6==4
    if m==198:return r%6!=4
    if m==420:return r%6 in (0,4)
    if m==88:return r%8==2*int(tag[0])
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    c+=int(t%4==int(tag[0]))
    n=1+e
    ninth={"L":(0,0),"B":(1,0),"C":(1,1)}.get(tag[1])
    return L+8+200*((z,j)==ninth),b,c,n,z


def install():
    base.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
