"""One list per case for the two restrictions at 336 and 600."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low600V import check as ref
base,core,prev,cut=ref.base,ref.core,ref.prev,ref.cut
price,request,envelope=ref.price,ref.request,ref.envelope
install,position,cell=ref.install,ref.position,ref.cell
lists=tuple(f"{a}-{q}-{p}" for a in ("012","013") for q in range(4)
            if (a,q)!=("012",2) for p in "DF")
tags=tuple(f"{t}-{m}" for t in lists for m in (336,600))


def code_for(tag):
    return ref.code_for(tag.rsplit("-",1)[0]+"89")


def allowed(tag,m,r,code,u,c):
    if m in (112,280):return r%4==0
    if m in (198,396,462):return r%6==4
    if m==420:return r%12 in (0,4,10)
    if m==336 and tag.endswith("-336"):return r%12 in (6,10)
    if m==600:return r%12==4 if tag.endswith("-600") else r%6 in (0,4)
    return ref.allowed(tag,m,r,code,u,c)


def certificates():
    weights=base.certificates(here,lists)
    return {t:weights[t.rsplit("-",1)[0]] for t in tags}


def run(tag,cert,bounds):
    code=code_for(tag)
    core.allowed=lambda m,r,x,u,c:allowed(tag,m,r,x,u,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    grouped=sum(210 not in missing and base.paired(job[1][1]) for _,(missing,depth,job) in req)
    prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,grouped,val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    cert=certificates()
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
