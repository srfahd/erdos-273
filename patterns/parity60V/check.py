"""Parity of 240 and half of 112 in the exterior case."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from exterior60V import check as m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,request,factors,cell=m.price,m.request,m.factors,m.cell


def code_for(tag):
    a=m.code_for(tag[:4])
    return (*a[:-5],tag[-1],int(tag[-2]),*a[-5:])


def allowed(n,r,code,u,c):
    if n==378:return r%6==4
    if n==112 and code[-7]=="H":return r%4!=0
    if n==240 and code[-7]=="P":return r%2==1
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,large,stage=m.position(z,t,j,k,params)
    b+=int(z==1 and j==params[-6])
    assert b<=4
    return a,b,c,s,omit,large,stage


def install():
    m.install()
    six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"0H","0P","1","3"}
    for q in "013":
        for j in "01":
            for case in "HP":
                key=q+case if q=="0" else q
                yield q+"XLB"+j+case,data[key]


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0
               for (_,z,l,u,d,e,f,order),v in keys)
    print(tag,count,val,flush=True)
    assert val>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests margin")
    for tag,cert in weights():run(tag,bounds,cert)
