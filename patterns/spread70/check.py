"""One quarter inside the half of 28, with 150 and 210 both odd."""

from functools import cache
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from lostBO import check as b
from other0100 import check as a

core,Q,six=b.core,b.Q,b.prev.prev
all_cuts=tuple("555T 553T 333T 335T 555D 553D 333D 335D 555B 553B 333B 335B 555O 553O 333O 335O LSX 35X 53X 331B 331O 551B 551O 00 01 0S 10 11 1S 330 331D 331T 550 551D 551T".split())
cuts=all_cuts
tags=tuple(format(n,"03b") for n in range(8))


def code_for(cut,tag):
    loss=tuple(81-len(core.domain(cut)[z][0][0]) for z in range(2))
    assert min(loss)>=0 and sum(loss)<=4
    return (1,0,1,1,0,*loss,tag)


def allowed(m,r,code,u,c):
    if m in (150,210):
        return r%6 in (0,4)
    if m==126:
        return True
    return a.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    s,h,p=map(int,params[-1])
    q=t%8
    L=200+200*(z==0)+40*(q%2==p)+200*(q%4==s)+200*(z==0 and q%2==h)
    return L,int(q%2==0)+z,1+z,0


@cache
def cell(z,caps,L,h,k,active):
    assert not active
    H,high,pure,_=a.cell(0,caps,L,h,k)
    d,e,f=caps
    B=Q(max(0,1000*h-7*e),7*(1000-e))
    C=Q(max(0,1000*k-11*f),11*(1000-f))
    return H,high,pure,C*(1-H)*B+Q(max(0,L-1000),1000-d)


def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    job=(core.geometry(z,l,u,c)[0],caps,tuple(order),b.envelope(z,l,u,caps,code)[0])
    return z<2 and l>=2 and u%2==1,job


@cache
def price(req):
    omit,job=req
    prices=core.task(job)
    return prices | {70:0} if omit else prices


def install():
    from row270 import sieve
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.mixed is core.mixed
    assert sieve.mixed is core.mixed
    assert core.mixed[70]==(1,0,1,1,0)
    core.mixed[70]=(3,0,1,1,0)
    b.positions=position
    six.cell=cell
    core.geometry=b.geometry
    core.factors=lambda z,l,u,caps,code:b.envelope(z,l,u,caps,code)[:3]
    core.allowed=allowed
    core.request=request


def test(cut,tag,path,bounds):
    code=code_for(cut,tag)
    cert=json.load(gzip.open(path))
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={k:price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    return cut,tag,count,sum(omit for omit,job in req),val,extra,val+extra


def setup():
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    return core.revised(note,update)


def source(cut,tag):
    return here/(cut+"-"+tag+".gz")


@cache
def bounds():
    return setup()


def compute(job):
    cut,tag=job
    row=test(cut,tag,source(cut,tag),bounds())
    price.cache_clear()
    return row


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    jobs=[(cut,tag) for cut in cuts for tag in tags]
    if "--minimum" in sys.argv[5:]:
        data=(here/(sys.argv[3][2:]+".txt")).read_text().splitlines()[1:]
        jobs=[tuple(min(data,key=lambda x:int(x.split()[-1])).split()[:2])]
    print("geometry case tests omissions base credit margin")
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for row in pool.map(compute,jobs):
            print(*row,flush=True)
            assert row[-1]>0
