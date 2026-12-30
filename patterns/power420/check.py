"""The location of 420 forced by the quarter support of 150 and 210."""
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
from fractions import Fraction as Q
from functools import cache


def labels(bits):
    yield from ("199999","009999","019999","031999","033999")
    if bits=="111":
        yield "030999"
        return
    yield from ("030099","030199","030399")
    for x in "24":
        for y in ("09","10","11"):
            yield "030"+x+y


tags=tuple(f"{bits}-012-012-{m}" for bits in ("101","111") for m in labels(bits))


def code_for(tag):
    name,m=tag.rsplit("-",1)
    code=prev.code_for(name)
    return code[:-2]+tuple(map(int,m))+code[-2:]


def allowed(m,r,code,u,c):
    half,slot,x,y,w,j=code[-8:-2]
    if m in (126,198,330,378,462):return r%6==4
    if m in (250,280):return r%2==0
    if m==270:return r%6==0
    if m==240:return r%6 in (0,4)
    if m==420:return r%6==0 and r%4==2*half
    if m==88 and slot!=9:return r%8==2*slot
    if m==112:return r%2==0 and (x==9 or r%16==2*x)
    if m==336:return r%6==4 and (y==9 or r%16==2*y)
    if m==396:return r%6==4 and (w==9 or r%4==2*w)
    return prev.allowed(m,r,code[:-8]+code[-2:],u,c)


def position(z,t,j,k,params):
    half,slot,x,y,w,j0=params[3:-2]
    L,h,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    L+=8+200*(z==0 and j==0)
    h+=(t%8==x)+(z==1 and t%8==y)+(z==1 and j%3==0)
    c+=(t%4==slot)+(z==1 and t%2==w and j%3==j0)
    e+=z==0 and t%2==half
    return L,h,(c,e)


@cache
def cell(z,caps,a,h,k):
    c,e=k
    v=prev.base.single(0,caps,a,h,c,e,z)
    return v if h+e<=5 else (*v[:3],Q(max(0,a-1000),1000-caps[0]))


def install():
    prev.install()
    b.positions=position
    b.prev.prev.cell=cell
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
    print("case tests averages base credit margin")
    for tag in tags:
        row=test(tag,bounds,json.load(gzip.open(here/(tag+".gz"))))
        print(*row,flush=True)
        assert row[-1]>0
