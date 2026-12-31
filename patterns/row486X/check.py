"""Shorten 180 and 270 together when one of the thirteen row slots is movable."""
from functools import cache
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from meet5X import check as m
core,cut,t,source=m.core,m.cut,m.t,m.source
request,cell=m.m.request,m.cell
cases=tuple(k+h+"x9" for k in ("0XL0","0XL2","3XL0") for h in "01"
            if k+h!="3XL01")+("3XL01X9",)+tuple("3XL01I"+i for i in "0246")


def code_for(tag):
    assert tag[:-1] in cases and tag[-1] in "012"
    code=m.code_for(tag[:5]+"A"+tag[5]+tag[-1])
    return (*code[:20],int(tag[6]),*code[20:])


def allowed(n,a,code,v,c):
    if n==336 and code[20]!=9:return a%12==4 and a%16==2*code[20]
    return m.allowed(n,a,code,v,c)


def position(z,t,j,k,params):
    r=params[6]
    a,b,c,omit=m.position(z,t,j,k,(*params[:6],*params[7:]))
    if z and t%8==r:b=min(4,b+1)
    return a,b,c,omit


@cache
def price(req):
    w,fixed,(z,d,job)=req
    if z!=5:return m.m.price(req)
    shape,caps,order,bands=job
    assert shape==((47,)*41,5) and d==(1,) and not w and not fixed
    assert core.mixed[270]==(1,3,1,0,0) and core.mixed[180]==(2,2,1,0,0)
    full=core.task(job)
    try:
        core.mixed[180]=(2,3,1,0,0)
        first=core.task(job)
        core.mixed[180]=(2,2,1,0,0)
        core.mixed[270]=(1,4,1,0,0)
        second=core.task(job)
    finally:
        core.mixed[180]=(2,2,1,0,0)
        core.mixed[270]=(1,3,1,0,0)
    return {n:(14*full[n]+first[n]+3*second[n]+17)//18 for n in full}


def install():
    m.m.install()
    m.m.m.six.positions=position
    core.allowed=allowed
    core.request=request



def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(cases)
    for k in cases:
        for y in "012":yield k+y,data[k]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base intersection margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
