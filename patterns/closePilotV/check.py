"""Use 352 and 400 on the difficult placement of 420 with 42."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
from omit240T.check import price
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut


tags=tuple(f"013-3-60{h}{u}" for h in (*range(8),9)
           for u in ((*range(8),9) if h in (3,7) else (8,)))


def code_for(tag):
    a,q,s=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),s)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,s=code[10:12]
    h,u400=map(int,s[-2:])
    if m==88:return r%8==6
    if m==112:return r%16==4
    if m==180:return r%12==0
    if m in (198,330,378,462):return r%6==4
    if m==240:return r%6==r%16==0
    if m==250:return r%2==0
    if m==270:return r%6==0
    if m==280:return r%8==4
    if m==336:return r%6==4 and r%16==0
    if m==352:return r%2==1 if h==9 else r%16==2*h
    if m==396:return r%12==10
    if m==400 and u400!=8:return r%2==1 if u400==9 else r%16==2*u400
    if m==420:return r%12==4
    if m==600:return r%6==r%8==0
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,s=params[3:5]
    h,u400=map(int,s[-2:])
    hit=z==j==0
    L+=8+200*hit+200*(z==0 and t%8==0)+200*(z==0 and t%2==0 and j%3==1)
    L+=40*(z==0 and t%4==0)+40*(t%8==u400)
    b+=int(z==1 and j==k)+int(t%8==2)+int(z==1 and t%8==0)
    c+=int(t%4==3)+int(z==1 and j%3==1)*(1+t%2)+int(h<8 and t==h)
    n=1+e-int(z==0 and t%2)+int(t%4==2)+int(z==1 and t%2==0)
    reduction=200*int(hit and t%4==1)
    return L-reduction,min(b,4),c,min(n,6-min(b,4)),reduction


@cache
def raw(z,caps,a,b,c,n):
    return halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))


@cache
def cell(z,caps,a,b,c,n,s):
    H,F,P,C=raw(z,caps,a,b,c,n)
    d=caps[0]
    if s:
        assert z==b==n==0 and a in (888,928) and s==200
        C+=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    if a>800 and z==b==n==0:
        assert a in (888,928)
        P*=Q(1000-a,200)
    return H,F,P,C


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=(0,1,2) if z else (9,)
    rows=[six.one(z,l,u,caps,code[7:],k) for k in ks]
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
    if z or l==1 or u%2==0:return (1,),row
    if l==2 and 3 not in code[-2]:return (3,),row
    if l>2 and u%4 not in code[-2]:return (1,),row
    absent,depths,(shape,caps,order,bands)=row
    perm=tuple(m for m in order if m!=70)+(70,)
    return (), (absent,depths,(shape,caps,perm,bands))


def install():
    base.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    six.positions=position
    six.cell=cell
    prev.b.envelope=envelope
    core.request=request


def run(tag,cert,bounds,permit=allowed):
    code=code_for(tag)
    core.allowed=lambda m,r,x,u,c:permit(tag,m,r,x,u,c)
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
