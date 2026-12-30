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
cell=halves.cell

tags=tuple(f"{a}-{q}" for a in ("012","013") for q in range(4)
           if a!="012" or q!=2)

def code_for(tag):
    a,q=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),)+code[-2:]

def allowed(tag,m,r,code,u,c):
    if m==88:return r%8==2*code[10]
    if m==250:return r%2==0
    if m==280:return r%2==0
    if m==600:return r%6 not in (0,4)
    if m==330:return r%6!=4
    if m in (240,270,336,420):return r%6 in (0,4)
    if m==378:return r%6==4
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)

def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    return L+8,b+int(z==1 and j==k),c+int(t%4==params[3]),1+e

def install():
    base.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope

if __name__=="__main__":
    base.verify(here,tags,install,code_for,allowed)
