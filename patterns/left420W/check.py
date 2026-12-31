"""No 420 in the progression of 30 with 70, 270 and 280 at the same digit."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from narrow240W import check as m
core,cut,Q,t=m.core,m.cut,m.Q,m.t
tags=tuple(e+r for e in "37" for r in ("009","109","010","011","110","111","112"))


def code_for(tag):
    assert tag in tags
    code=m.m.first.code_for("L309")
    return (*code[:-2],tuple(map(int,tag[1:])),("D",3,int(tag[0])),*code[-2:])


def allowed(n,a,code,u,c):
    y,h,w=code[-4]
    if n==420:return a%12==0
    if n==280:return a%4==0
    if n==396:return a%12==4+6*h
    return m.allowed(n,a,code,u,c)


def position(z,t,j,k,params):
    y,h,w=params[-4]
    a,b,c,s,width=m.position(z,t,j,k,params)
    return a,b,c+int(z and j%3==y)+int(z and t%2==h and j%3==w),s,width


cell=m.cell


def request(k,code,cut):
    return "T" if not k[1] else "-",m.m.prev.request(k,code,cut)


@cache
def price(row):
    how,data=row
    if how=="-":return m.m.prev.price(data)
    z,(job,flag,delta),extra=data
    assert not z and not flag and not delta and extra is None
    old=core.mixed[70],core.mixed[280],core.mixed[420]
    assert old==((1,0,1,1,0),(3,0,1,1,0),(2,1,1,1,0))
    try:
        def endpoint(a):
            core.mixed[70]=(1,a,1,1,0)
            core.mixed[280]=(3,a,1,1,0)
            core.mixed[420]=(2,a,1,1,0)
            return core.task(job)
        A,B=endpoint(1),endpoint(2)
        return {n:(5*A[n]+B[n]+5)//6 for n in A}
    finally:
        core.mixed[70],core.mixed[280],core.mixed[420]=old


def install():
    m.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


def source(tag):
    if tag[2]=="0":return "7000"
    if tag=="3111":return "3110"
    return tag


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(source(t) for t in tags)
    return {t:data[source(t)] for t in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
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
