"""Exclude the half of 60 at 112 with common digit at 70, 210 and 60."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small280V import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,request,factors=m.price,m.request,m.factors
position,cell=m.position,m.cell


code_for=m.code_for


def allowed(label,r,code,u,c):
    if label in (280,420):return True
    return m.allowed(label,r,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k+h for k in ("0","1","3","0DL") for h in "13"}
    for q in "013":
        for path in "BCDFX":
            for size in "LS":
                tag=q+path+size
                for h in "13":
                    yield tag+h,data[(tag if tag=="0DL" else q)+h]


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
    for tag,cert in weights():run(tag,bounds,cert)
