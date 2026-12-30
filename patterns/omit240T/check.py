"""Remove the trace of 70 in an eighth and a disjoint quarter."""
from functools import cache
from fractions import Fraction as Q
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low240T import check as first
base,six,prev,core,cut=first.base,first.six,first.prev,first.core,first.cut
from halves02.check import bound
tags=tuple(f"{r}{s}" for r in range(4) for s in (0,2))


def code_for(tag):
    return first.code_for(tag)


def allowed(tag,m,r,code,u,c):
    if m==280:return r%8==2*int(tag[-1])
    if m==88:return r%8==2*int(tag[0])
    return first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    r,s=map(int,params[3])
    X=z==0 and t%2==0 and j%3==0
    Y=z==0 and t%8==0
    a=L+8+200*X+200*Y+200*(z==1 and j==k//9)
    b+=int(z==1 and j==k%9)
    c+=int(t%4==r)
    keep=z==1 or (t%8!=0 and t%4!=3)
    n=min(6-b,keep+e+int(t%4==s))
    return a,b,c,n


@cache
def cell(z,caps,a,b,c,n):
    H,F,P,C=bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if a>800:
        assert z==0 and a==848 and n<=1
        P*=Q(1000-a,200)
    return H,F,P,C


@cache
def envelope(z,l,u,caps,code):
    if z>=3:return ((Q(),)*4,)*2,{},{},Q()
    rows=[six.one(z,l,u,caps,code[7:],k) for k in ((0,3,9) if z else (9,))]
    bands=rows[0][0]
    assert all(r[0]==bands for r in rows)
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def request(key,code,c):
    _,z,l,u=key[:4]
    row=prev.request(key,code,c)
    if z!=0:return (1,),row
    assert l>=2
    if l==2:return ((2,3) if u==0 else (3,)),row
    if u%4==3 or l==4 and u==0:
        absent,depths,(shape,caps,order,bands)=row
        perm=tuple(m for m in order if m!=70)+(70,)
        return (), (absent,depths,(shape,caps,perm,bands))
    return ((4,) if l==3 and u==0 else (1,)),row


def price(req):
    levels,row=req
    if levels==(1,):return base.price(row)
    if not levels:return base.price(row)|{70:0}
    assert 210 in row[0]
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    def clear():
        base.price.cache_clear()
        prev.prev.price.cache_clear()
    vals=[]
    try:
        for l in levels:
            clear()
            core.mixed[70]=(l,*old[1:])
            vals.append(base.price(row))
    finally:
        core.mixed[70]=old
        clear()
    return {m:(sum(r[m] for r in vals)+len(vals)-1)//len(vals) for m in vals[0]}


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
    cert=base.certificates(here,tags)
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
