"""The digit of 270 and two placements, with 70 and 210 at F and 270 by 30."""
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
from exteriorFV import check as pair
from union126 import check as base
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags=('03D', '13D', '33D', '1ND', '1SD', '1WD', '0O6', '3N6', '3S6', '3W6')
code_for,allowed,cell,request=prev.code_for,prev.allowed,prev.cell,prev.request


def position(z,t,j,k,params):
    case=params[-2]
    q,path,row=case
    a,b,c=base.position(z,t,j,k,params)
    b+=z*int(j%3==0)
    c+=int(t%4==int(q))
    ninth=not z and not j
    a+=200*ninth+8*(path!="3")
    s=200*int(ninth and (t%4==1 or (row=="6" and t%2)))
    if (path=="S" and not z and t%2) or (path=="W" and t%4==1):s+=8
    return a-s,b,c,s,False,t%2,case


@cache
def price(req):
    z,r,job=req
    if z>=1:return prev.price(req)
    actual=core.task(job)
    if not r:return actual
    shorter=pair.ordinary(job,(70,),0)
    return {m:((20-r)*actual[m]+r*shorter[m]+19)//20 for m in actual}


def install():
    prev.install()
    six.positions=position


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
