"""The two possible digits for 70 in orientation 101."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from rightDistinctW import check as first
from n5V import check as lift
Q,t,prev,core,cut=first.Q,first.t,first.prev,first.core,first.cut

from support101W.check import allowed
tags=("F00","F02","F10","T10","C00","C02")


def code_for(tag):
    assert tag in tags
    code=first.code_for("L"+tag[1:3]+"9")
    return (*code[:-2],tag,*code[-2:])


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c=first.position(z,t,j,k,params)
    s=40*int(tag[0]=="C" and z==j==0 and t%2)
    width=160 if tag[0]=="F" else (200 if j else 0)
    return a-s,b,c,s,width


@cache
def cell(z,caps,a,b,c,s,width):
    H,high,pure,_=first.cell(z,caps,a,b,c)
    if z:
        assert not s
        return H,high,pure,Q()
    d,e,f=caps
    assert d<=448<=a and a+s<=888
    if width!=200:
        B,C=(Q(max(0,1000*n-p*k),p*(1000-k)) for n,p,k in ((b,7,e),(c,11,f)))
        J=Q(width,1000-d)*(Q(max(0,1000*(b+1)-7*e),7*(1000-e))-B)
        alpha=[1-Q(1000,p*(1000-k)) for p,k in zip((5,7,11),caps)]
        assert min(alpha)>0
        def coeff(i,j,k):
            X,Y,Z=[Q(1) if p else 1-a/w for p,a,w in zip((i,j,k),(H,B,C),alpha)]
            if not i and not j:return max(Q(),X*Y-J/(alpha[0]*alpha[1]))*Z
            return X*Y*Z
        high=tuple(coeff(*bits) for bits in t.prev.bits3)
        pure=((1-H)*(1-B)-J)*(1-C)
        assert 0<=pure<=1
    return H,high,pure,Q(s,1000-d)


def request(key,code,cut):
    mode=("F" if code[-3][0]=="F" else "T") if key[1]==0 else "-"
    return mode,prev.request(key,code,cut)


@cache
def price(row):
    how,data=row
    if how=="-":return prev.price(data)
    if how=="F":return lift.price((1,data))
    z,(job,strip,delta),extra=data
    assert how=="T" and z==0 and not strip and not delta and extra is None
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        core.mixed[70]=(1,1,1,1,0)
        full=core.task(job)
        core.mixed[70]=(1,2,1,1,0)
        short=core.task(job)
    finally:
        core.mixed[70]=old
    return {m:(5*full[m]+short[m]+5)//6 for m in full}


def install():
    first.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    from support101W.check import weights as original
    assert set(data)==set(tags)-{"F10","T10"}
    data["F10"]=data["T10"]=original()["L109"]
    return {tag:data[tag] for tag in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in tests}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
