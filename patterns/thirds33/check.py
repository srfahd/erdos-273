"""Fibre witnesses in each third for three quarters on each side."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even210 import check as base

core,b=base.core,base.base
cut="555T"
from itertools import combinations


def flipped(s):
    return "".join(sorted(s.translate(str.maketrans("02","20"))))


def cases():
    for x in map("".join,combinations("0123",3)):
        for y in map("".join,combinations("0123",3)):
            if (x,y)<=(flipped(x),flipped(y)):
                yield x,y


tags=tuple(f"{bits}-{x}-{y}-{z}" for bits in ("101","111")
           for x,y in cases() for z in (0,1))


def code_for(tag):
    bits,x,y,z=tag.split("-")
    return (*base.code_for(bits),int(z),tuple(map(int,x)),tuple(map(int,y)))


def allowed(m,r,code,u,c):
    if m==210:return r%6==4
    if m==150:return r%6==0
    return base.allowed(m,r,code[:-3],u,c)


def position(z,t,j,k,params):
    L,h,c=base.positions(z,t%8,params[:3])
    keep=t%4 in params[4+z] and (z!=params[3] or j%3!=0)
    return L+40*(z==0 and keep),h,(c,int(z==1 and keep))


@cache
def cell(z,caps,L,h,k):
    c,extra=k
    return base.single(0,caps,L,h,c,extra,0)


def request(key,code,c):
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
    job=(core.geometry(z,l,u,c)[0],caps,perm,b.envelope(z,l,u,caps,code)[0])
    ternary=(1,2) if z==code[-3] and present else (1,)
    return absent,depths,ternary,job


@cache
def price(req):
    absent,depths,ternary,job=req
    vals=[]
    for depth in depths:
        for j in ternary:
            for m in (150,210):
                prefix=(2,1) if m in absent else (depth,j)
                core.mixed[m]=(*prefix,*core.mixed[m][2:])
            vals.append(core.task(job))
    for m in (150,210):
        core.mixed[m]=(1,1,*core.mixed[m][2:])
    n=len(vals)
    row={m:(sum(v[m] for v in vals)+n-1)//n for m in vals[0]}
    return row | {m:0 for m in absent}


def install():
    from row270 import sieve
    if "--signed" in sys.argv:
        from all270 import signed
        assert signed.mixed is core.mixed
    assert sieve.mixed is core.mixed
    assert core.mixed[150]==(1,1,2,0,0)
    assert core.mixed[210]==(1,1,1,1,0)
    b.positions=position
    b.prev.prev.cell=cell
    core.geometry=b.geometry
    core.factors=lambda z,l,u,caps,code:b.envelope(z,l,u,caps,code)[:3]
    core.allowed=allowed
    core.request=request


def test(tag,bounds):
    code=code_for(tag)
    cert=json.load(gzip.open(here/(tag+".gz")))
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={k:price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    price.cache_clear()
    return tag,count,sum(len(t)==2 for _,d,t,_ in req),sum(len(d)==len(t)==2 for _,d,t,_ in req),val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed") and not sys.argv[4:]
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {p.stem for p in here.glob("*.gz")}==set(tags)
    print("case tests ternary joint base credit margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
