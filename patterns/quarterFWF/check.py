"""Locate 88 if 70 and 100 use the digit of 150 and A is proper."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from spare100W import check as m

Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,request,price,cell=m.code_for,m.request,m.price,m.cell
compare=m.compare
tags=tuple(q+h+v+y+s for q,h,_,y,s in m.tags if q!="3" for v in "01")


def allowed(n,r,code,u,c):
    q,h,v,y,s=code[-2]
    if n==420:
        return r%12==4*int(v)
    return m.allowed(n,r,(*code[:-2],q+h+"U"+y+s,code[-1]),u,c)


def position(z,t,j,k,params):
    q,h,v,y,s=params[-2]
    a,b,c,lost=m.m.position(z,t,j,k,(q+h+s,params[-1]))
    if z and j%3==int(y):
        c+=1
    if not z and t%4!=int(s):
        lost+=1
    return a,b,c,lost,0,z,int(z==int(v) and t%2==0)


def install():
    m.install()
    six.positions=position
    core.allowed=allowed


def weights():
    old=m.weights()
    with gzip.open(here/"weights.gz") as stream:
        new=json.load(stream)
    assert set(new)==set("0000 0010 0100 0110 1010 1110 2000 2010 2100 0013 1013".split())
    return {tag:new.get(tag[:3]+tag[-1],old[tag[:2]+"F"+tag[3:]]) for tag in tags}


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
