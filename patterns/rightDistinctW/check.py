"""Exclude 270 with 42 for distinct digits of 70 and 210 in orientation 101."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from union198 import check as prev
from fifth180V import weighted3
from meetDistinctV.check import cell

Q,t,x,core,cut = prev.Q,prev.t,prev.x,prev.core,prev.cut

tags=tuple(c+s for c in "BC" for s in ("009","029","109","300","302","304"))

def code_for(tag):
    case,q,i,k=tag
    code=prev.code_for("101"+case)
    # Last digit gives the quarter expected by union198.
    return (*code[:-1],int(k),"101"+case+i+q)

def allowed(m,r,code,u,c):
    if m==112:return r%16==2*int(code[-1][4])
    if m==336:return r%12==4 and (code[-2]==9 or r%16==2*code[-2])
    if m in (198,330,378,396,462):return r%6==4
    if m in (240,280,420,600):return r%2==0
    return prev.allowed(m,r,code,u,c)

def position(z,t,j,k,params):
    a,b,c=prev.position(z,t,j,k,params)
    return a,b+int(t%8==int(params[-1][4]))+int(z and t%8==params[-2]),c

def install():
    prev.install()
    weighted3.install(core)
    core.allowed=allowed
    t.prev.positions=position
    t.prev.cell=cell

def source(k):return k[1]

def weights():
    with gzip.open(here/"weights.gz") as stream:
        data=json.load(stream)
    assert set(data)=={source(t) for t in tags}
    return {t:data[source(t)] for t in tags}

def run(tag,bounds,cert):
    code=code_for(tag)
    req={prev.request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:prev.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0

if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    print("case tests margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
