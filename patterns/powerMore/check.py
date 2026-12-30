"""The locations of 336 and 462 forced by the quarter support of 150 and 210."""
from pathlib import Path
import gzip
import json
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from sixQuarters import check as prev

core,b,cut=prev.core,prev.b,prev.cut
labels=(336,462)
tags=tuple(f"{bits}-012-012-{m}" for bits in ("101","111") for m in labels)


def code_for(tag):
    name,m=tag.rsplit("-",1)
    code=prev.code_for(name)
    return code[:-2]+(int(m),)+code[-2:]


def allowed(m,r,code,u,c):
    if m in (126,198,330,378,396):return r%6==4
    if m in (112,250,280):return r%2==0
    if m==270:return r%6==0
    if m==code[-3]:return r%6==0
    if m in (240,336,420,462):return r%6 in (0,4)
    return prev.allowed(m,r,code[:-3]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,h,c=prev.position(z,t,j,k,params[:3]+params[-2:])
    return L+8+200*(z==0 and j==0),h+(z==1 and j%3==0),c


def install():
    prev.install()
    b.positions=position
    core.allowed=allowed


def test(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[prev.request(k,code,cut) for k,v in keys]
    jobs={k:prev.price(k) for k in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    prev.price.cache_clear()
    return tag,count,sum(len(depths)==2 for _,depths,_ in req),val,extra,val+extra


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    install()
    bounds=core.revised(note,update)
    assert {p.stem for p in here.glob("*.gz")}==set(tags)
    print("case tests averages base excess margin")
    for tag in tags:
        row=test(tag,bounds,json.load(gzip.open(here/(tag+".gz"))))
        print(*row,flush=True)
        assert row[-1]>0
