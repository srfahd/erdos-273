"""Further placements with 270 small or discarded."""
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
    return (*a[:-5],tag[6],int(tag[4]),a[-5],int(tag[5]),*a[-3:])


def allowed(n,r,code,u,c):
    if n==378:return r%6==4
    if n==280 and code[-7]=="P":return r%4==2
    if n==462 and code[-7]=="R":return r%6!=4
    if n==240:return r%2==0
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,large,stage=m.position(z,t,j,k,params)
    b+=int(z==1 and j==params[-6])
    assert b<=5
    b=min(4,b)
    return a,b,c,s,omit,large,stage


def install():
    m.install()
    six.positions=position
    core.allowed=allowed



def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={q+h for q in ("00","02","10","30") for h in "PR"}
    for qe in ("00","02","10","30"):
        for j in "01":
            for case in "PR":
                yield qe[0]+"XLB"+j+qe[1]+case,data[qe+case]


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
