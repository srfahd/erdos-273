"""A third at 198 and a quarter at 280 in case 0DS2."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from functools import cache
from same112DV import check as prev
from markRightFV import check as joint
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,factors=prev.request,prev.price,prev.factors
tags=("00","02","10","12")


def code_for(tag):
    base=prev.code_for("0DS2")
    return (*base[:14],tag,*base[14:])


@cache
def support():
    text=(prev.here/"supportD.txt").read_text().splitlines()
    assert text[-1]=="PASS"
    rows={}
    for line in text[3:-1]:
        m,d,*rest=map(int,line.split())
        assert 48%d==0 and m%d==0 and m not in rows
        rows[m]=(d,set(rest))
    assert len(rows)==76
    return rows


def allowed(m,r,code,u,c):
    if not prev.allowed(m,r,code,u,c):return False
    if m in support():
        d,S=support()[m]
        if r%d not in S:return False
    if m in (198,462):return r%6==4
    if m==280:return r%8==2*int(code[14][1])
    return True


def position(z,t,j,k,params):
    p,q=map(int,params[0])
    a,b,c,s,omit,large=prev.position(z,t,j,k,params[1:])
    return a,b,c+z*(j%3==p),s,omit,large,int(t%4==q)


@cache
def cell(z,caps,a,b,c,s,omit,large,extra):
    if not z and not extra:return prev.cell(z,caps,a,b,c,s,omit,large)
    assert not omit and not s and not large and b<=5 and a<=640
    return joint.cell(z,caps,a,b,c,s,omit,0,(extra,None),shorten=False)


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={k for k in tags}
    for t in tags:yield t,data[t]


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
