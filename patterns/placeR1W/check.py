"""Place 112, 240 and 378 when 270 lies in the progression of 42."""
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


tags=tuple(m+q+d for m in ("112","240","378") for q in "013" for d in "BC")


def code_for(tag):
    assert tag in tags
    code=prev.code_for("101-023-0123")
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==250:return r%2==0
    if m==270:return r%6==4
    if m==int(tag[:3]):return r%6!=4 if m==378 else r%2==1
    if tag[:3]=="378" and m in (112,240):return r%2==0
    if m==280:return r%2==0
    if m==330:return r%6==4
    if m==198:return r%6==4
    if m==420:return r%6 in (0,4)
    if m==88:return r%8==2*int(tag[3])
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    c+=int(t%4==int(tag[3]))
    n=1+e
    ninth=(1,int(tag[4]=="C"))
    return L+8+200*((z,j)==ninth),b,c,n,z


def install():
    base.install()
    six.positions=position
    six.cell=cell


if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
