"""Use the distinct digits on tests entirely contained in the retained set."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from sixQuarters import check as prev
from union126 import check as ux

core,b,cut=prev.core,prev.b,prev.cut
Q=ux.Q
pairs=("00","01","02","03","10","11","13","30","31","33")
tags=tuple(o+"-"+pair for o in ("101","111") for pair in pairs)


def code_for(tag):
    bits,digits=tag.split("-")
    x,y=map(int,digits)
    masks=tuple(tuple(q for q in range(4) if q!=i) for i in (x,y))
    return (*prev.base.code_for(bits),*masks)


def allowed(m,r,code,u,c):
    if m in (126,198,330,378,396):return r%6==4
    if m in (270,420):return r%6 in (0,4)
    if m in (250,280):return r%2==0
    return prev.allowed(m,r,code,u,c)


def position(z,t,j,k,params):
    L,h,c=prev.base.positions(z,t%8,params[:3])
    return L+8+40*(z==0 and t%4 in params[3]),h+int(z==1 and j%3==0),(c,int(z==1 and t%4 in params[4]),params[5])


@cache
def cell(z,caps,a,h,k):
    c,extra,full=k
    if full:
        assert extra==z==1
        return ux.cell(1,caps,a,h,c)
    return prev.base.single(0,caps,a,h,c,extra,z)


def full(z,l,u,code):
    return z==1 and all(t%4 in code[-1] for t in range(u,8,2**(l-1)))


def envelope(z,l,u,caps,code):
    return b.envelope(z,l,u,caps,code+(full(z,l,u,code),))


def ordinary(key,code,c):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    present=None
    depths=(2,)
    if z<2:
        mask=code[-2+z]
        n=sum((q-u)%min(4,2**(l-1))==0 for q in mask)
        if n:
            present=(150,210)[z]
            if n==3:
                assert l==1
                depths=(1,2)
            elif n==1 and l==2:
                depths=(3,)
    absent=tuple(m for m in (150,210) if m!=present)
    perm=tuple(m for m in order if m not in absent)+absent
    job=(core.geometry(z,l,u,c)[0],caps,perm,envelope(z,l,u,caps,code)[0])
    return absent,depths,job



def request(key,code,c):
    _,z,l,u,d,e,f,order=key
    caps=d,e,f
    use=full(z,l,u,code)
    if not use:
        absent,depths,job=ordinary(key,code,c)
        return False,(absent,depths,job)
    job=(core.geometry(z,l,u,c)[0],caps,tuple(order),envelope(z,l,u,caps,code)[0])
    v=Q(200,1000-d)
    masses=[1-cell(z,caps,*position(z,q,0,0,code[7:]+(True,)))[0] for q in range(u,8,2**(l-1))]
    T=[min(U,2*v) for U in masses]
    def bands(values,reverse):
        r=tuple(core.band(sorted(values,reverse=reverse),a) for a in range(1,5))
        return ux.correct((r,r),l)
    extra=bands([1-t for t in T],False),bands([U-t for U,t in zip(masses,T)],True)
    return True,(job,0,Q(),extra)


def price(req):
    use,job=req
    return ux.x.union(job) if use else prev.price(job)


def install():
    prev.install()
    b.positions=position
    b.prev.prev.cell=cell
    core.allowed=allowed
    core.factors=lambda z,l,u,caps,code:envelope(z,l,u,caps,code)[:3]
    core.request=request


def test(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[key for key,w in cert if key[0]=="p"]
    req=[request(key,code,cut) for key in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    prev.price.cache_clear()
    return tag,count,sum(use for use,job in req),val


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed")
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {p.stem for p in here.glob("*.gz")}==set(tags)
    print("case tests union margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
