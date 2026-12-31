"""The class at 180 on H with the digit of 60."""
from functools import cache
from pathlib import Path
import sys
import gzip
import json
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from digitX import check as prev
Q,gr,core,t,cut,source=prev.Q,prev.gr,prev.core,prev.t,prev.cut,prev.source
cases=tuple(k+e for k in prev.prev.cases for e in "023467" if k[5]=="D")


allowed=prev.allowed


def code_for(tag):
    assert tag in cases
    code=prev.code_for(tag+"F")
    return (*code[:21],"T",*code[22:])


def position(z,t,j,k,params):
    a,b,c,omit,s=prev.position(z,t,j,k,params)
    assert not s
    if not z and t%2==0 and j%3==0:
        assert not omit and a in (640,840)
        omit=True
    return a,b,c,omit


@cache
def cell(z,caps,a,b,c,omit):
    if z or a!=840:return prev.cell(z,caps,a,b,c,omit)
    assert omit and caps[0]<800
    H,high,pure,_=gr.cell(z,caps,800,b,c,True)
    return H,high,pure*Q(152,200),Q()


request=prev.request


@cache
def price(req):
    w,fixed,(z,depths,job)=req
    if z or not depths:return prev.price(req)
    assert not w and not fixed and depths in ((1,),(2,))
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        core.mixed[70]=(2,1,1,1,0)
        full=core.task(job)
        core.mixed[70]=(2,2,1,1,0)
        short=core.task(job)
    finally:
        core.mixed[70]=old
    return {n:(full[n]+short[n]+1)//2 for n in full}


def install():
    prev.install()
    prev.prev.prev.prev.m.six.positions=position
    prev.prev.prev.prev.m.six.cell=cell
    core.request=request
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    old={k[:-1]:c for k,c in prev.weights() if k[-1]=="F" and k[:-1] in cases}
    assert set(cases)==set(old) and set(data)<=set(cases)
    assert len(data)==7 and len(cases)==36
    for tag in cases:yield tag,(data if tag in data else old)[tag]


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
