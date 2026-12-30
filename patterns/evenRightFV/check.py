"""Both even quarters of 88 with 270 by 42."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right250FV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
stems=("0S9","0W9","0N0","0N1","0N2","0N3","0N9")
tags=tuple(s+p for s in stems for p in "BC")
code_for=prev.code_for
request,reduction,cell,price=prev.request,prev.reduction,prev.cell,prev.price


def allowed(m,r,code,u,c):
    case=code[-2]
    if m==112 and case[1]=="N":
        return r%2==1 if case[2]=="9" else r%16==2*int(case[2])
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    case=params[-2]
    _,path,e,p=case
    a,b,c,s,omit,odd,_=prev.position(z,t,j,k,("0"+path+p,params[-1]))
    b+=int(t%8==int(e))
    return a,b,c,s,omit,odd,case


def install():
    prev.install()
    six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(stems)
    return {t:data[t[:3]] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    assert val+add>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights().items():
        run(tag,bounds,cert)
