"""A duplicate of 40 from 270 in the progression of 42."""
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
tags=("3OB","3OC")
code_for,request,price=prev.code_for,prev.request,prev.price
cell,reduction=prev.cell,prev.reduction


def allowed(m,r,code,u,c):
    if m==112:return r%16==0
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,odd,case=prev.position(z,t,j,k,params)
    assert not omit and not s
    s=200*int(z==1 and j==int(case[-1]=="C") and t%4==1)
    return a-s,b+int(t%8==0),c,s,omit,odd,case


def install():
    prev.install()
    six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    return dict.fromkeys(tags,data)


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
