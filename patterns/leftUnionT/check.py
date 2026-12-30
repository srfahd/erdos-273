"""Disjoint thirds at 198 and 396 in the remaining region of 270."""
from functools import cache
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from left336T import check as earlier
from opp336T import check as half
base,prev,six,cut=earlier.base,earlier.prev,earlier.six,earlier.cut
core,joint,code_for,raw=base.core,earlier.joint,earlier.code_for,earlier.raw
tags=[]
for r,x,h in product("013","DF","01"):
    prefix=r+x+h
    if (r,h)!=("3","1"):
        tags.append(prefix)
        continue
    for p in ("01","10","12"):
        if x=="D":
            tags.append(prefix+p)
        else:
            tags.append(prefix+p+"R")
            tags.extend(prefix+p+q+w for q in "024" for w in ("00","01","E"))
tags=tuple(tags)


def allowed(tag,m,r,code,u,c):
    if m==462:return r%6==4
    if m==396:return r%6==4 and r%4==2*int(tag[2])
    if m==336:return r%6==4 and (len(tag)<=6 or r%16==2*int(tag[5]))
    if m==112 and tag=="3F0":return r%4==0
    if m==180 and len(tag)>5:
        if tag.endswith("R"):return r%12==10
        if tag.endswith("E"):return r%2==1
        return r%12==0
    return earlier.first.allowed(tag,m,r,code,u,c)


def position(z,t,j,k,params):
    L,b,c,n,s=earlier.first.position(z,t,j,k,params)
    tag=params[3]
    if tag=="3F0" and t%8==0:
        b=int(t%2==0)+z*(1+int(j%3==0)+int(j==k))
    if len(tag)>3:
        if z:
            c+=int(j%3==int(tag[3]))+int(t%2==1 and j%3==int(tag[4]))
            if len(tag)>6:b=min(4,b+int(t%8==int(tag[5])))
        else:
            n-=int(t%4==3)
            if len(tag)==8 and t%2==0 and j%3==int(tag[7]):L+=200
    return L,b,c,n,s


@cache
def cell(z,caps,a,b,c,n,s):
    if b and a-s>800:
        assert not z and a==848 and not s and n==1
        return raw(z,caps,a,b,c,n)
    return half.cell(z,caps,a,b,c,n,s)


def selector(tag,z,l,u):
    if z==1 and l>=2 and u%2==int(tag[2]):return 198,396,2


def request(tag,key,code,c):
    if len(tag)>3 and key[1]==0:
        assert key[2]>=2
        return "omit",half.request(key,code,c)
    return "usual",joint.request(selector,tag,key,code,c)


def price(req):
    mode,job=req
    return half.price(job) if mode=="omit" else joint.price(job)


def install():
    earlier.first.install()
    six.positions=position
    six.cell=cell


def run(tag,cert,bounds):
    code=code_for(tag)
    core.allowed=lambda m,r,x,u,c:allowed(tag,m,r,x,u,c)
    core.request=lambda key,x,c:request(tag,key,x,c)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req=[core.request(k,code,cut) for k,v in keys]
    jobs={r:price(r) for r in set(req)}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for k,v in keys)
    credit=sum(v*prev.b.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    extra=credit*10**15//weight
    together=sum(210 not in absent and base.paired(job[1][1]) for _,(_,(absent,_,job)) in req)
    prev.prev.price.cache_clear()
    base.price.cache_clear()
    return tag,count,together,val,extra,val+extra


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
