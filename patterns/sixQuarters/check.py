"""Price all pairs of masks totalling five quarters in 101 and 111."""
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
    for n in (2,3):
        for a in map("".join,combinations("0123",n)):
            for b in map("".join,combinations("0123",5-n)):
                other=flipped(a),flipped(b)
                if (a,b)<=other:
                    yield (a,"123") if a in ("02","13") and b=="013" else (a,b)


tags=tuple(f"{bits}-{x}-{y}" for bits in ("101","111") for x,y in cases())


def code_for(tag):
    bits,x,y=tag.split("-")
    return (*base.code_for(bits),tuple(map(int,x)),tuple(map(int,y)))


def allowed(m,r,code,u,c):
    if m==210:return r%6==4
    if m==150:return r%6==0
    return base.allowed(m,r,code[:-2],u,c)


def position(z,t,j,k,params):
    L,h,c=base.positions(z,t%8,params[:3])
    return L+40*(z==0 and t%4 in params[3]),h,(c,int(z==1 and t%4 in params[4]))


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
    return absent,depths,job


@cache
def price(req):
    absent,depths,job=req
    vals=[]
    for depth in depths:
        for m in (150,210):
            core.mixed[m]=(2 if m in absent else depth,*core.mixed[m][1:])
        vals.append(core.task(job))
    for m in (150,210):
        core.mixed[m]=(1,*core.mixed[m][1:])
    if len(vals)==1:
        row=vals[0]
    else:
        x,y=vals
        row={m:(x[m]+y[m]+1)//2 for m in x}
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
    return tag,count,sum(len(depths)==2 for _,depths,_ in req),val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3] in ("--fast","--signed") and not sys.argv[4:]
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {p.stem for p in here.glob("*.gz")}==set(tags)
    print("case tests averages base credit margin")
    for tag in tags:
        row=test(tag,bounds)
        print(*row,flush=True)
        assert row[-1]>0
