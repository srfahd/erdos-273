"""Combine a disjoint third and ninth on the side of 42."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from opp336T import check as prev336
from union198T import check as joint
first=prev336.first
base,six,prev,cut=first.base,first.six,first.prev,first.cut
core,code_for,raw=base.core,first.code_for,first.raw
cell=prev336.cell
tags=("1D8939","1F8939")+tuple(
    f"{r}{x}{t}{h}{d}{v}" for r,t in ((0,8),(3,0)) for x in "DF"
    for h in range(2) for d in range(2)
    for v in ((0,2,4) if (r,x,h,d)==(3,"F",1,1) else (9,)))


def choices(tag):
    return int(tag[0]),*map(int,tag[2:])


def allowed(tag,m,r,code,u,c):
    q,t,h,d,v=choices(tag)
    if m==112:return r%4==0 if t==8 else r%16==2*t
    if m==462:return r%6==4
    if m==336:return r%6==4 and (r%4==0 if v==9 else r%16==2*v)
    if m==396:return r%6==4 and (h==9 or r%4==2*h)
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n,s=first.position(z,t,j,k,params)
    tag=params[3]
    q,x,h,d,v=choices(tag)
    b+=int(q!=3 and t%8==x)+int(z==1 and t%8==v)
    if z==0 and t%4==3:n-=1
    if z==1 and j%3==d:c+=1+int(t%2==h)
    return L,min(4,b),c,n,s


def selector(tag,z,l,u):
    if z==1:return 126,378,6


def request(key,code,c):
    if key[1]==1:return joint.request(selector,code[10],key,code,c)
    return prev336.request(key,code,c)


def price(req):
    if req[0]==(126,378,6):return joint.price(req)
    return prev336.price(req)


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    rows=[base.six.one(z,l,u,caps,code[7:],k) for k in ((1,2) if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    first.install()
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope
    core.request=request


def run(tag,cert,bounds):
    code=code_for(tag)
    core.allowed=lambda m,r,x,u,c:allowed(tag,m,r,x,u,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.b.envelope(z,l,u,(d,e,f),code)[3]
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
    cert=base.certificates(here,tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
