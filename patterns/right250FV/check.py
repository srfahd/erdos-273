"""Common F with 270 by 42. The parity of 250 and quarter of 88."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even250FV import check as prev
from union126 import check as common
from ninthFV.check import ordinary
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
stems=("03","13","33","1C","1N")
tags=tuple(s+p for s in stems for p in "BC")
code_for=prev.code_for
request,reduction,cell=prev.request,prev.reduction,prev.cell


def allowed(m,r,code,u,c):
    if m==270:return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    case=params[-2]
    q,path,p=case
    a,b,c=common.position(z,t,j,k,params)
    odd=t%2
    a+=8*(path!="3")+200*(z==1 and j==int(p=="C"))
    b+=z*int(j%3==0)
    c+=int(t%4==int(q))
    covered=(path=="C" and z==0 and t%4==1
             or path=="S" and z==0 and odd or path=="W" and t%4==1)
    s=8*int(covered)
    return a-s,b,c,s,False,odd,case


@cache
def price(req):
    z,r,job=req
    if z:return prev.price(req)
    actual=core.task(job)
    if not r:return actual
    shorter=ordinary(job,(70,),0)
    return {m:((20-r)*actual[m]+r*shorter[m]+19)//20 for m in actual}


def install():
    prev.install()
    six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(stems)
    return {t:data[t[:2]] for t in tags}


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
