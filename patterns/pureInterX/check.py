"""Shorten mixed supports after removing the cells covered by a pure class."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from restoreX import check as m
core,cut,t,source=m.core,m.cut,m.t,m.source
position,cell=m.position,m.cell
targets={"C":432,"P":576}


def code_for(tag):
    assert tag[0] in targets and tag[6]!="H" and tag[-1]=="1"
    return (tag[0],m.code_for(tag[1:]))


def allowed(n,a,code,v,c):
    if n==180:return a%12==11
    return m.allowed(n,a,code,v,c)


def request(key,code,cut):
    return m.request(key,code,cut)


@cache
def price(flag,req):
    w,fixed,(z,d,job)=req
    if z!=5:return m.price(req)
    shape,caps,order,bands=job
    assert shape==((47,)*41,5) and d==(1,) and not w and not fixed
    assert core.mixed[180]==(2,2,1,0,0) and core.mixed[270]==(1,3,1,0,0)
    full=core.task(job)
    try:
        if flag=="P":
            core.mixed[180]=(3,2,1,0,0)
            core.mixed[270]=(3,3,1,0,0)
            short=core.task(job)
            return {n:(11*full[n]+4*short[n]+14)//15 for n in full}
        assert flag=="C"
        core.mixed[180]=(3,2,1,0,0)
        narrow=core.task(job)
        core.mixed[180]=(2,3,1,0,0)
        low=core.task(job)
        core.mixed[180]=(3,3,1,0,0)
        both=core.task(job)
        # Deduct the lower bound both[n]-1, then round the half upwards.
        result={n:(full[n]+narrow[n]+low[n]-both[n]+2)//2 for n in full}
        assert min(result.values())>=0
        return result
    finally:
        core.mixed[180]=(2,2,1,0,0)
        core.mixed[270]=(1,3,1,0,0)


def install():
    m.install()
    core.allowed=allowed
    core.request=request


def weights():
    for tag,cert in m.weights("S"):
        if tag[5]!="H":
            for flag in targets:yield flag+tag,cert


def compare(tag,cert,bounds):
    flag,code=code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[request(key,code,cut) for key,v in tests]
    jobs={r:price(flag,r) for r in set(req)}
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
