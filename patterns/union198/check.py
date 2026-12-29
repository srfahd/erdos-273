"""Enlarged union with a changing ninth and two mixed strip corrections."""

from functools import cache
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
tags = ("101B","101C","101L0","101L1","101L3","111B","111C","111L")

def code_for(tag):
    # Enable the d=88 overlap only with 60 on the side of 40 and 270 in R0.
    return (1,int(tag=="111L"),1,1,0,0,0,*([0]*7),tag)
price = prev.price

def allowed(m,r,code,u,c):
    tag = code[-1]
    z = r%3+3*(r%2)
    if m==250:return r%2==0
    if m==126:return z==1
    if m==198:return z!=1
    if m==88 and len(tag)>4:return r%8==2*int(tag[-1])
    if m==270:
        return z in {"L":(0,),"B":(1,),"C":(1,)}[tag[3]]
    return prev.allowed(m,r,code[:-1]+(tag[:3],),u,c)

def position(z,t,j,k,params):
    tag = params[-1]
    a,b,c = prev.position(z,t,j,k,(tag[:3],))
    row = (z,j)
    if {"L":(0,0),"B":(1,0),"C":(1,1)}.get(tag[3])==row:
        a += 200
    return a+8,b+z*(j%3==0),c+int(str(t%4)==tag[-1])

cell = prev.cell

@cache
def strips(l,u,caps,code):
    v = Q(200,1000-caps[0])
    rows = []
    for j in range(9):
        row = []
        for q in range(u,8,2**(l-1)):
            U = 1-cell(1,caps,*position(1,q,j,0,code))[0]
            T = min(U,2*v)
            assert v<=T<=U
            row.append((1-T,U-T))
        rows.append(row)
    def matrix(k):
        columns=[]
        for a in range(1,5):
            r = [core.band(sorted((v[k] for v in row),reverse=bool(k)),a) for row in rows]
            r.sort(reverse=bool(k))
            assert r[0]==r[2]
            columns.append((r[0],sum(r[3:],Q())/6))
        return prev.correct(tuple(zip(*columns)),l)
    return matrix(0),matrix(1)

def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    req = x.request(k,code,cut)
    assert req[1:]==(0,Q())
    return z,req,strips(l,u,(d,e,f),code) if z==1 else None

def install():
    t.install()
    prev.six.positions=position
    prev.six.cell=cell
    core.allowed=allowed
    core.request=request

def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[(k,v) for k,v in cert if k[0]=='p']
    req={request(k,code,cut) for k,v in keys}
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
    assert set(tags)=={p.stem for p in here.glob("*.gz")}
    print("case tests margin")
    for tag in tags:run(tag,bounds)
