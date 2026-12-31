"""Positions of 88 if 70 and 100 use the fifth digit and A is proper."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from spare100W import check as m

Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,request,price,cell=m.code_for,m.request,m.price,m.cell
compare=m.compare
tags=tuple(q+h+y+z+w+s
           for q,s in ("00","10","20","03","13")
           for h,y in ("00","01","10","11","12")
           for z in "01" for w in "01")


def allowed(n,r,code,u,c):
    q,h,y,z,w,s=code[-2]
    if n==420:
        return r%6==4*int(z) and r%4==2*int(w)
    return m.allowed(n,r,(*code[:-2],q+h+"G"+y+s,code[-1]),u,c)


def position(z,i,j,k,params):
    q,h,y,zone,half,s=params[-2]
    a,b,c,lost=m.m.position(z,i,j,k,(q+h+s,params[-1]))
    if z and j%3==int(y):
        c+=1
    overlap=0
    if not z and not j and i%4!=int(s):
        overlap=40*lost
        lost=4
    active=int(z==int(zone) and i%2==int(half))
    return a-overlap,b,c,lost,overlap,z,active


def install():
    m.install()
    six.positions=position
    core.allowed=allowed


def weights():
    old=m.weights()
    return {tag:old[tag[:2]+"F"+tag[2]+tag[-1]] for tag in tags}


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
