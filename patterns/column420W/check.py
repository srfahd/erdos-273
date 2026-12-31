"""420 in R0 lies on the half of 28 and agrees with 270 at five."""
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from narrow240W import check as m
from union280W.check import fast
core,cut,Q,t=m.core,m.cut,m.Q,m.t
cell=m.cell
tags=('30','31')


def code_for(tag):
    assert tag in tags
    code=m.m.first.code_for("L309")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    e,q=map(int,code[-3])
    if n==240:return r%6==0 and r%16==2*e
    if n==420:return r%12==6*q
    return m.m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    e,q=map(int,params[-3])
    a,b,c=m.m.first.position(z,t,j,k,params)
    inside=not z and t%2==q==0
    if not z and t%8==e:a+=200
    return a,b+int(inside),c,0,200*int(not inside and j!=0)


def request(key,code,cut):
    _,z,l,u,*rest=key
    req=m.m.prev.request(key,code,cut)
    if z:return "-",req
    q=int(code[-3][1])
    if q==1:return 'T',req
    if l>1:return (0 if u%2 else 3),req
    return 2,req


@cache
def price(row):
    how,data=row
    if how in ("-","T"):return m.m.price(row)
    z,(job,flag,delta),extra=data
    assert z==0 and not flag and not delta and extra is None
    shape,caps,order,bands=job
    old,second=core.mixed[70],core.mixed[420]
    assert old==(1,0,1,1,0) and second==(2,1,1,1,0)
    try:
        core.mixed[420]=(2,1,0,1,0)
        if how==3:
            perm=tuple(x for x in order if x!=70)+(70,)
            return core.task((shape,caps,perm,bands))|{70:0}
        assert how in (0,2)
        core.mixed[70]=(how or 1,1,1,1,0)
        long=core.task(job)
        core.mixed[70]=(how or 1,2,1,1,0)
        short=core.task(job)
    finally:
        core.mixed[70],core.mixed[420]=old,second
    return {n:(5*long[n]+short[n]+5)//6 for n in order}


def install():
    m.install()
    t.prev.positions=position
    core.allowed=allowed
    core.request=request
    if "--fast" in sys.argv:core.task=fast


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return data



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
