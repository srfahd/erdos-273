"""Price an active height of six rows for 270 over the original thirteen lists."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check as m
else:
    import check as m
core=m.core

@cache
def price(req):
    w,fixed,(z,d,job)=req
    normal=m.price(req)
    if z!=5:return normal
    assert not w and not fixed and d==(1,)
    old=core.mixed[270]
    assert old==(1,3,1,0,0)
    try:
        core.mixed[270]=(1,4,1,0,0)
        short=core.task(job)
    finally:
        core.mixed[270]=old
    assert set(short)==set(normal)
    return {n:(normal[n]+short[n]+1)//2 for n in normal}


def allowed(n,a,code,v,c):
    if n==270:return a%6==5
    return m.allowed(n,a,code,v,c)


def install():
    m.install()
    core.allowed=allowed


def compare(tag,cert,bounds):
    code=m.code_for(tag)
    tests=[(key,v) for key,v in cert if key[0]=="p"]
    req=[m.request(key,code,m.cut) for key,v in tests]
    jobs={r:price(r) for r in set(req)}
    n,val=core.check(code,m.cut,None,cert,bounds,jobs)
    assert n==len(tests)
    weight=sum(v for _,v in tests)
    saving=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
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
    for tag,cert in m.weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
