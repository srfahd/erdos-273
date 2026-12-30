"""Simultaneous placements at 240 in the common-F case with 270 by 30."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from moreLeftFV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
request,price,factors=prev.request,prev.price,prev.factors
tags=("0O","3O","2D","4D","2F","4F")


def code_for(tag):
    head=prev.code_for("3N0")
    return (*head[:-2],tag,*head[-2:])


@cache
def support():
    rows={}
    path=prev.here/"support.txt"
    source=path.read_text().splitlines()
    assert source[-1]=="PASS"
    for line in source[3:-1]:
        m,d,*rest=map(int,line.split())
        assert m not in rows and 144%d==0 and m%d==0
        rows[m]=(d,set(rest))
    assert len(rows)==82
    return rows


def allowed(m,r,code,u,c):
    if not prev.allowed(m,r,code,u,c):return False
    if m in support():
        d,S=support()[m]
        if r%d not in S:return False
    tag=code[14]
    if m==240:return r%16==2*int(tag[0])
    if m==352 and tag=="0O":return r%16==6
    return True


def position(z,t,j,k,params):
    tag=params[0]
    a,b,c,s,omit,odd,case=prev.position(z,t,j,k,params[1:])
    assert not omit
    if tag=="0O":c+=int(t==3)
    if not z and t%8==int(tag[0]):
        assert not s
        s=200*int(not j and tag[1]=="D")+48*int(tag[1]=="F")
        a+=200-s
    return a,b,c,s,False,odd,case


@cache
def cell(z,caps,a,b,c,s,omit,odd,case):
    if a<1000:return prev.cell(z,caps,a,b,c,s,omit,odd,case)
    d=caps[0]
    assert not z and a==1088 and s==0 and d<800
    return Q(800-d,1000-d),(Q(),)*8,Q(),Q(88,1000-d)


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {t:data[t] for t in tags}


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
