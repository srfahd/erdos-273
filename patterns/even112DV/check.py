"""One bound for any violation among six required placements."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small280V import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six

from exterior60V import check as mark
request,price,factors=prev.request,prev.price,prev.factors
targets=(240,330,378,198,462,336)
tags=tuple(q+k+"L9" for q in "013" for k in "BCDF")


def code_for(tag):
    a=prev.code_for(tag[:4])
    return (*a[:-4],int(tag[4]) if len(tag)>4 else -1,*a[-4:])


def wanted(tag):
    if len(tag)>4:return targets[3:]
    return targets[:3] if tag[0]=="0" else targets


def allowed(m,r,code,u,c):
    if m==280:return r%2==0
    if m==420:return r%12 in (0,4,10)
    if code[-5]>=0:
        if m==240:return r%2==0
        if m in (330,378):return r%6==4
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,large=prev.position(z,t,j,k,params)
    b+=int(z==1 and j==params[-5])
    assert b+(0 if omit else 1+z)<=6
    return a,b,c,s,omit,large,params[-5]>=0


def cell(z,caps,a,b,c,s,omit,large,stage):
    assert large
    return mark.cell(z,caps,a,b,c,s,omit,large,"B" if stage else "A",648)


def install():
    prev.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set("013RD")
    for tag in tags:yield tag,data[tag[0]]
    for tag in tags:
        if tag[0]=="0":
            for j in range(9):yield tag+str(j),data["R" if tag[1] in "BC" else "D"]


def violation(m,r):
    if m==336:return r%12!=4
    if m==240:return r%2!=0
    return r%6!=4


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    total=sum(v for k,v in keys)
    gains=[]
    def report(prices,weight,gap):
        assert total==weight
        for m in wanted(tag):
            f=prices[m]
            candidates=range(gcd(m,144))
            assert all(allowed(m,r,code,None,cut) for r in candidates)
            assert all(f[r]>=0 for r in candidates)
            unrestricted=max(f[r] for r in candidates)
            bad=max(f[r] for r in candidates if violation(m,r))
            gains.append((unrestricted-bad)*10**15//(core.S*total))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//total
    assert len(gains)==len(wanted(tag)) and n==len(keys)
    margin=val+add+min(gains,default=0)
    print(tag,n,val,add,*gains,margin,flush=True)
    assert margin>0


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit","gains[first or last three, or all]","margin")
    for tag,cert in weights():
        run(tag,bounds,cert)
