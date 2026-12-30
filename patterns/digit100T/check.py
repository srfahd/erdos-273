"""100 cannot use the digit of 70 and 210 with 270 in the region of 42."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from share100T import check as basic
from half280T import check as joint
base,cut=basic.base,basic.cut
special=("3-00","3-10")
tags=basic.tags

def certificates():
    weights=base.certificates(basic.here,basic.tags)
    weights.update(base.certificates(here,special))
    return weights

def code_for(tag):
    return joint.code_for(tag+("-0" if tag in special else "-9"))

def allowed(tag,m,r,code,u,c):
    if tag in special:return joint.allowed(tag+"-0",m,r,code,u,c)
    return basic.allowed(tag,m,r,code[:13]+code[-2:],u,c)

def position(z,t,j,k,params):
    if params[6]==0:
        data=joint.position(z,t,j,k,params)
    else:
        data=basic.position(z,t,j,k//9,params[:6]+params[-2:])
    return (*data[:4], t%2)

def install():
    joint.install()
    base.six.positions=position
    base.six.cell=basic.bound

if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    base.core.tables(note)
    install()
    bounds=base.core.revised(note,update)
    weights=certificates()
    print("case tests grouped base credit margin")
    for tag in tags:
        row=base.run(tag,weights[tag],bounds,code_for(tag),allowed)
        print(*row,flush=True)
        assert row[-1]>0
