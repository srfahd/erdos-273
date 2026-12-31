"""The half of 280 under the 70 and 270 agreement in orientation 101."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from match88W import check as m
core,cut,t,Q=m.core,m.cut,m.t,m.Q
request,price,position,cell=m.request,m.price,m.position,m.cell
tags=("039x9",)


def code_for(tag):
    assert tag in tags
    code=m.m.first.code_for("L309")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    if n==280:return r%4==2
    return m.allowed(n,r,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    return {tags[0]:data}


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
