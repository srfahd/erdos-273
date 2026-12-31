"""Place 336 and 378 after a ninth of 70 is covered by 270."""
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from same60W import check as m
from functools import cache
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price0=m.price
from halves02.check import bound
tags=tuple(q+m for q in "013" for m in ("378","H336"))


def code_for(tag):
    code=m.code_for(tag[0]+"L")
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    tag=code[-3]
    if n==270:return r%6==0
    if n in (250,280):return r%2==0
    if n in (198,330):return r%6==4
    if n==420:return r%12 in (0,4,10)
    path=tag[1:]
    if n==336 and path=="H336":return r%12!=4
    if n==378 and path=="378":return r%6!=4
    return m.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    a,b,c,_=m.position(z,t,j,k,params)
    y=int(z==j==0)
    s=40*int(not z and t%4==1)
    return a+8+200*y-s,b,c,1+z-y,s


def request(k,code,cut):
    job,strip,delta=m.m.prev.x.request(k,code,cut)
    assert not strip and not delta
    z=k[1]
    return z,(1 if z else 2,),job


@cache
def price(row):
    z,depth,job=row
    if depth==(1,):return price0(row)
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


@cache
def cell(z,caps,a,b,c,n,s):
    assert not z or 7*(1000-caps[1])>=2000
    H,high,pure,sav=bound(z,caps,min(a,800),b,c,n,z==1)
    if a>800:
        assert not z and n==0 and a==848 and caps[0]<800
        pure*=Q(1000-a,200)
    d=caps[0]
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    return H,high,pure,sav if z else credit


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//sum(v for k,v in keys)
    return count,val,credit,val+credit


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {k:data[k] for k in tags}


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
