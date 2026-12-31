"""Testing 280 against the position of 420 with three and four quarters."""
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


tags=tuple(m+q for m in ("E280","H420") for q in "013")


def code_for(tag):
    assert tag in tags
    code=prev.code_for("101-023-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==250:return r%2==0
    if m==270:return r%6 in (0,4)
    if m==280 and tag[0]=="E":return r%2==1
    if m==420:return r%12==6 if tag[0]=="H" else r%6 in (0,4)
    if m==88:return r%8==2*int(tag[-1])
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    c+=int(t%4==int(tag[-1]))
    n=1+e+int(tag[0]=="H" and z==0 and t%2==1)
    return L+8,b,c,n


def install():
    base.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
