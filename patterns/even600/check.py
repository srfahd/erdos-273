"""Location of 600 in orientation 101 when the first set consists of quarters 0 and 2."""
from pathlib import Path
import sys
import gzip
import json

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fourTwo import group
from fourTwo import check as prev
core,b,cut=prev.core,prev.b,prev.cut
six,price,cell=group.six,group.price,group.cell
request=prev.request
tags=("0","1","3")


def code_for(tag):
    base=prev.code_for("101-02-0123")
    return base[:-2]+(int(tag),)+base[-2:]


def allowed(m,r,code,u,c):
    if m==88:return r%8==2*code[-3]
    if m==600:return r%2==1
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    a,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    return a,b,(c+int(t%4==params[3]),e)


def install():
    prev.install()
    six.positions=position
    six.cell=group.cell
    b.envelope=group.envelope
    core.factors=lambda z,l,u,caps,code:b.envelope(z,l,u,caps,code)[:3]
    core.allowed=allowed


def run(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    grouped=sum(210 not in missing and group.paired(job[1][1]) for missing,depth,job in req)
    price.cache_clear()
    return tag,count,grouped,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
