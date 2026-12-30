"""Contradict agreement of 100 and 40 when 270 lies with 42."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from cross100T import check as cross
from half280T.check import envelope
from even270T.check import cell
base,core,six=cross.base,cross.core,cross.six
prev,cut=cross.prev,cross.cut
tags=("0","1","3")

def code_for(tag):
    return cross.code_for("L"+tag)

def allowed(m,r,code,u,c):
    if m in (112,240):return r%2==0
    if m in (198,270,330,378,396):return r%6==4
    return cross.allowed(m,r,code,u,c)

def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    a=L+8-40*(t%4==1)+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    c+=int(t%4==int(params[3][-1]))
    return a,b,c,1+e,z

def install():
    cross.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope
    core.allowed=allowed

if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    cert=base.certificates(here,tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        row=cross.run("L"+tag,cert[tag],bounds)
        print(tag,*row[1:],flush=True)
        assert row[-1]>0
