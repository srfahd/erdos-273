"""Restrict 420 and 280, and keep both 378 and 198 outside the third of 126."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from quarterUWU import check as m

Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
code_for,request,price,cell=m.code_for,m.request,m.price,m.cell
compare=m.compare


def cases():
    for s in "03":
        for h,y in ("00","01","10","11","12"):
            for z,w in ("00","01","10","11"):
                quarters="9"
                if z+w=="10":
                    if h=="1" and y!="0":
                        quarters="13"
                    elif s=="3" and (h=="1" or y=="1"):
                        quarters="0123"
                for i in quarters:
                    tag="3"+h+y+z+w+i+s
                    yield tag,z+s if h=="0" and w=="0" else "spare"


sources=dict(cases())
tags=tuple(sources)
assert len(list(cases()))==len(tags)


def allowed(n,r,code,u,c):
    q,h,y,z,w,i,s=code[-2]
    if n==280 and i!="9":
        return r%8==2*int(i)
    return m.allowed(n,r,(*code[:-2],q+h+y+z+w+s,code[-1]),u,c)


def position(z,t,j,k,params):
    q,h,y,v,w,i,s=params[-2]
    a,b,c,lost,r,mark,p=m.position(z,t,j,k,(q+h+y+v+w+s,params[-1]))
    return a,b,c,lost,r,mark,int(p or t%4==int(i))


def install():
    m.install()
    six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:
        data=json.load(stream)
    assert set(data)==set(sources.values())-{"spare"}
    old=m.m.weights()
    return {tag:old[tag[:2]+"F"+tag[2]+tag[-1]] if key=="spare" else data[key]
            for tag,key in sources.items()}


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
