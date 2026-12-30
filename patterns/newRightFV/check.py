"""Force the lift of 250 in the progression of 42 case."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right250FV import check as prev
from evenLeftFV import check as clip
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=("3SB","3SC","3WB","3WC")
code_for,cell=prev.code_for,prev.cell
request,price,factors=clip.request,clip.price,clip.factors


def allowed(m,r,code,u,c):
    if m==112:return r%16==0
    if m in (240,280,420):return r%2==0
    if m in (330,378):return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,odd,case=prev.position(z,t,j,k,params)
    return a,b+int(t%8==0),c,s,omit,odd,case


def install():
    clip.install()
    six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"S","W"}
    return {t:data[t[1]] for t in tags}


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
