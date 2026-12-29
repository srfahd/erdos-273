"""Small 270, 280 or 420 in the distinct-digit case."""

from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from union126 import check as prev

Q,t,x,core,cut = prev.Q,prev.t,prev.x,prev.core,prev.cut
code_for,request,price = prev.code_for,prev.request,prev.price
cell = prev.cell
tags = ("101P","101D","111P","111D","101A","101B","111A","1110","1111","1113")

def allowed(m,r,code,u,c):
    tag = code[-1]
    case = tag[3]
    if m==250:return r%2==0
    if m==126:return r%6==4
    if case=="P" and m==280:return r%2==1
    if case=="D" and m==420:return r%2==1
    if case not in "PD":
        if m==270:return r%2==1
        if m==198:return (r%6==4)==(case!="A")
        if m==88 and case.isdigit():return r%8==2*int(case)
    return prev.allowed(m,r,code[:-1]+(tag[:3],),u,c)

def position(z,t,j,k,params):
    tag = params[-1]
    a,b,c = prev.position(z,t,j,k,(tag[:3],))
    return a+8,b+z*(j%3==0),c+int(str(t%4)==tag[-1])

def install():
    prev.install()
    x.physical=lambda z,q,j,caps,params:cell(z,caps,*position(z,q,j,0,params))
    prev.six.positions=position
    core.allowed=allowed

def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    req={request(k,code,cut) for k,v in cert if k[0]=='p'}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    print(tag,count,val,flush=True)
    assert val>0

if __name__=="__main__":
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    assert set(tags)=={f.stem for f in here.glob("*.gz")}
    print("case tests margin")
    for tag in tags:run(tag,bounds)
