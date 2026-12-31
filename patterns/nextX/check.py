"""Separate 396 from all regions except 1 and test two placements in region 3."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from loc198X import check as m
core,cut,t,cell,request,source=m.core,m.cut,m.t,m.cell,m.request,m.source
cases=tuple(t+k for t in ("0XL0","0XL2","1XL0","3XL0") for k in "DEF")+("1XL0A","1XL0C")
target={"D":(396,0),"E":(396,3),"F":(396,11),"A":(270,3),"C":(540,3)}
price=m.price


def code_for(tag):
    head=m.m.code_for(tag[:4])
    assert tag[:5] in cases
    y=int(tag[5])
    assert y in (0,1,2)
    return (*head[:14],9,9,y,target[tag[4]],*head[14:])


def allowed(n,a,code,v,c):
    if n==198:return a%6==4
    label,residue=code[17]
    if n==label:return a%(6 if n==270 else 12)==residue
    return m.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    q,i,y,(label,residue)=params[:4]
    assert q==i==9 and label in (270,396,540)
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[4:])
    assert large and not s
    if z and y==j%3:c+=1
    return a,b,c,omit,0


def install():
    m.install()
    core.allowed=allowed
    m.six.positions=position


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:
        for y in "012":yield k+y,data[k]


def run(tag,cert,bounds):
    code=code_for(tag)
    keys=[key for key,w in cert if key[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k in keys}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(keys)
    assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0 for _,z,l,u,d,e,f,order in keys)
    print(tag,n,val,flush=True)
    assert val>0


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests margin")
    for tag,cert in weights():run(tag,cert,bounds)
