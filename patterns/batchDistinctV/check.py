"""Extra placements on the union of two distinct digits."""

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

Q,t,x,core,cut = prev.Q,prev.t,prev.x,prev.core,prev.cut

tags=tuple((here/"cases.txt").read_text().split())

def code_for(tag):
    case,m = tag.split("-")
    if tag in ("111L3-600","101L3-336"):case=case[:4]+"X3"
    code = prev.code_for(case)
    return (code[0],int(case.startswith("111L")),*code[2:7],int(m),*code[8:])

def allowed(m,r,code,u,c):
    if m == code[7]:
        if m==112:return r%4!=0
        if m==336:return r%12!=4
        if m in (240,600):return r%2==1
        assert m==462
        return r%6!=4
    if m==112 and "X" in code[-1]:return r%16==0
    if m in (198,330,378,396):return r%6==4
    if m in (280,420):return r%2==0
    return prev.allowed(m,r,code,u,c)

def position(z,t,j,k,params):
    a,b,c=prev.position(z,t,j,k,params)
    if "X" in params[-1]:
        b += int(t%8==0)
    return a,b,c

def install():
    prev.install()
    weighted3.install(core)
    core.allowed=allowed
    t.prev.positions=position

def weights():
    with gzip.open(here/"weights.gz") as stream:
        data=json.load(stream)
    assert set(data)=={t.replace("C","B") for t in tags}
    return {t:data[t.replace("C","B")] for t in tags}

def run(tag,bounds,cert):
    code=code_for(tag)
    req={prev.request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:prev.price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0

if __name__=="__main__":
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    print("case tests margin")
    for tag,cert in weights().items():run(tag,bounds,cert)
