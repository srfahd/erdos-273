"""Shortening the second target to the half opposite 28 in R0."""
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
import gzip,json,sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from odd420R import check as prev

core,base=prev.core,prev.base
first=prev.first
cuts,tags=prev.cuts,prev.tags


def allowed(m,r,code,u,c):
    return True if m==420 else prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    return (*prev.position(z,t,j,k,params),int(z==0 and t%2==1))


@cache
def cell(z,caps,L,h,k,extra):
    H,W,P,_=base.single(extra,caps,L,h,k,0,0)
    return H,W,P,0


def request(key,code,cut):
    _,z,l,u,d,e,f,order=key
    job,strip,delta=first.prev.request(key,code,cut)
    assert not strip and not delta
    omit=z==0 and l>=2 and u%2==0
    pair=z==0 and l>=2 and u%2==1 and 7*(1000-e)>=2000
    return job,pair,omit


def price(req):
    job,pair,omit=req
    fees=first.price((job,pair))
    return fees | {210:0} if omit else fees


def install():
    from row270 import sieve
    if "--paired" in sys.argv:
        from pairedFast import accel
        accel.install(first)
        assert accel.mixed is core.mixed
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.mixed is core.mixed
    assert sieve.mixed is core.mixed
    assert core.mixed[210]==(1,1,1,1,0)
    core.mixed[210]=(2,1,1,1,0)
    base.base.positions=position
    base.base.prev.prev.cell=cell
    core.allowed=allowed
    core.factors=lambda z,l,u,caps,code:base.base.envelope(z,l,u,caps,code)[:3]
    core.request=request


def verify(cut,tag,cert,bounds):
    code=prev.code_for(cut,tag)
    req=[request(k,code,cut) for k,v in cert if k[0]=="p"]
    jobs={k:price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    first.price.cache_clear()
    return cut,tag,count,sum(r[1] for r in req),sum(r[2] for r in req),val


@cache
def setup():
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    return core.revised(note,update)


def source(cut):
    return here/(cut+".gz")


def replay(task):
    cut,bits=task
    bounds=setup()
    with gzip.open(source(cut)) as f:
        certs=json.load(f)
    assert set(certs)==set(tags)
    return [verify(cut,tag,certs[tag],bounds) for tag in bits]


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    assert {source(c) for c in cuts}==set(here.glob("*.gz"))
    tasks=[(cut,tags) for cut in cuts]
    if "--minimum" in sys.argv[4:]:
        data=(here/(sys.argv[3][2:]+".txt")).read_text().splitlines()[1:]
        cut,tag=min(data,key=lambda x:int(x.split()[-1])).split()[:2]
        tasks=[(cut,(tag,))]
    print("geometry case tests grouped omissions margin")
    with ProcessPoolExecutor(max_workers=int(sys.argv[4])) as pool:
        for rows in pool.map(replay,tasks):
            for row in rows:
                print(*row,flush=True)
                assert row[-1]>0
