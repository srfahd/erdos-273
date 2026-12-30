"""Testing 600 with 270 in the region of 30 and 70 in the row of 60."""
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from halves02 import check as halves
from thirds420.check import envelope
from omit240T.check import price
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut



def choices(a,q,p):
    if q!=3:
        return ("89",)
    return ("80","83","19","39","99","01")+(("21",) if a=="013" else ())


tags=tuple(f"{a}-{q}-{p}{v}" for a in ("012","013") for q in range(4)
           if (a,q)!=("012",2) for p in "DF" for v in choices(a,q,p))


def code_for(tag):
    a,q,k=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),k[0],int(k[1]),int(k[2]))+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,p,h,d=code[10:14]
    if m==88:return r%8==2*q
    if m in (250,280):return r%2==0
    if m==600:return r%6 not in (0,4)
    if m in (240,336,420):return r%6 in (0,4)
    if m in (330,378):return r%6==4
    if m==270:return r%6==0
    if m==112 and h!=8:return r%2==1 if h==9 else r%16==2*h
    if m==198 and d!=9:return (r%6==4)==(d<3)
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,p,h,d=params[3:7]
    hit=z==j==0
    a=L+8+200*hit
    b+=int(z==1 and j==k)+int(h in (0,2) and t%8==h)
    c+=int(t%4==q)+int(z==1 and j%3==d)
    n=1+e-int(z==0 and t%2 and t%4 in params[-2])
    s=0
    if hit and p=="D" and t%4==1:
        s=200
    if hit and p=="F" and t%4!=1:
        s=40*(t%4 in params[-2])+40*(t%4==3)
    return a-s,min(4,b),c,n,s


@cache
def raw(z,caps,a,b,c,n):
    return halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))


@cache
def cell(z,caps,a,b,c,n,s):
    H,F,P,C=raw(z,caps,a,b,c,n)
    d=caps[0]
    if s:
        assert z==0 and (a,s) in ((888,200),(608,40),(808,80),(808,40))
        C+=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    if a>800:
        assert z==0 and a in (808,848,888,1088) and n<=1 and b==0
        if a>=1000:
            return H,(Q(),)*8,Q(),C
        P*=Q(1000-a,200)
    return H,F,P,C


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
