"""Separate 270 and 540 on region 3 by marking 180 in region 0."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from loc198X import check as m
core,cut,t,cell,request,source=m.core,m.cut,m.t,m.cell,m.request,m.source
cases=tuple(t+k for t in ("0XL0","0XL2","3XL0") for k in "OH")
price=m.price


def code_for(tag):
    head=m.m.code_for(tag[:4])
    assert tag[:5] in cases
    y=int(tag[5])
    assert y in (0,1,2)
    return (*head[:14],9,9,y,tag[4],*head[14:])


def allowed(n,a,code,v,c):
    if n in (198,396):return a%6==4
    if n==270:return a%6==3
    if n==540:return a%12==3
    if not m.allowed(n,a,code,v,c):return False
    if n==180:return (a%12==0)==(code[17]=="H")
    return True


def position(z,t,j,k,params):
    q,i,y,stage=params[:4]
    assert q==i==9
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[4:])
    assert large and not s
    if z and y==j%3:c+=1
    if stage=="H" and not z and not t%2 and not j%3:a+=200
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
