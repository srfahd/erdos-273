"""Coincident eighths of 112 and 336 when 250 is small."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from functools import cache
from markSmall60V import check as prev
from grouped40V.check import ordinary
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,code_for=prev.request,prev.price,prev.code_for
factors=prev.factors
tags=tuple(t for t in prev.tags if t[0]!="1")


@cache
def support():
    text=(prev.here/"support.txt").read_text().splitlines()
    assert text[-1]=="PASS"
    rows={}
    for line in text[3:-1]:
        m,d,*rest=map(int,line.split())
        assert 24%d==0 and m%d==0 and m not in rows
        rows[m]=(d,set(rest))
    assert len(rows)==39
    return rows


def allowed(m,r,code,u,c):
    if not prev.allowed(m,r,code,u,c):return False
    if m in support():
        d,S=support()[m]
        if r%d not in S:return False
    if m==336:return r%16==2*code[-4]
    return True


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,params)
    return a,b+z*(t%8==params[-4]),c,s,omit,large


@cache
def cell(z,caps,a,b,c,s,omit,large):
    assert not large
    if not z:return prev.cell(z,caps,a,b,c,s,omit,large)
    assert a<=640 and not s and not omit and b<=5 and c+1<=10
    assert 7*(1000-caps[1])>=2000
    return (*ordinary(z,caps,a,b,c,0,1)[:3],Q())


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k.replace("C","B") for k in tags}
    for t in tags:yield t,data[t.replace("C","B")]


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
    assert (val+add<0 if tag in ("0BS2","0CS2","0DS2") else val+add>0)


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    for tag,cert in weights():run(tag,bounds,cert)
