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
tags = tuple(bits+s for bits in ("101","111") for s in "ASLBC")
code_for = prev.code_for
price = prev.price

def allowed(m,r,code,u,c):
    tag = code[-1]
    z = r%3+3*(r%2)
    if m==250:return r%2==1
    if m==126:return z==1
    if m==198:return (z==1)==(tag[3]!="A")
    if m==270:
        return z in {"A":range(6),"S":(3,5),"L":(0,),"B":(1,),"C":(1,)}[tag[3]]
    return prev.allowed(m,r,code[:-1]+(tag[:3],),u,c)

def position(z,t,j,k,params):
    tag = params[-1]
    a,b,c = prev.position(z,t,j,k,(tag[:3],))
    row = (z,j)
    if {"L":(0,0),"B":(1,0),"C":(1,1)}.get(tag[3])==row:
        a += 200
    return a,b+z*(j%3==0),c

@cache
def cell(z,caps,a,b,c):
    return (*prev.cell(z,caps,a,b,c)[:3],Q(max(a-1000,0),1000-caps[0]))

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
    weight=sum(v for k,v in keys)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    print(tag,count,val,extra,val+extra,flush=True)
    assert val+extra>0

if __name__=="__main__":
    note,update = map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3] in ("--fast","--signed")
    print("case tests base excess margin")
    for tag in tags:run(tag,bounds)
