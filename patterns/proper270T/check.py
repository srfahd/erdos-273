"""Exclude 270 outside both regions with a proper first mask in 111."""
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
from share100T.check import bound as shortened
from omit240T.check import price
base=halves.base
prev,core,six=base.prev,base.core,base.six
cut=base.cut


def stages(a,q):
    if q==1 or (a=="012" and q==0):return ("free",)
    if q!=3:return ("out","in")
    return ("out","100","60e","600","601","603")+(("602",) if a=="013" else ())


tags=tuple(f"{a}-{q}-{s}" for a in ("012","013") for q in range(4)
           if (a,q)!=("012",2) for s in stages(a,q))


def code_for(tag):
    a,q,s=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),s)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,s=code[10:12]
    if m==88:return r%8==2*q
    if m in (240,420):return r%6 in (0,4)
    if m==270:return r%6 not in (0,4)
    if m in (250,280):return r%2==0
    if m==378:return r%6==4
    if m==330 and s!="free":return (r%6==4)==(s!="out")
    if m==112 and s.startswith("60"):
        return r%2==1 if s=="60e" else r%16==2*int(s[-1])
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,s=params[3:5]
    b+=int(z==1 and j==k)
    c+=int(t%4==q)
    mark=z*int(s not in ("free","out"))
    n=1+e
    loss=-1
    if s=="100":
        loss=int(t%2==1) if z else (1+t%2)*int(t%4 in params[-2])
    if s.startswith("60"):
        if s in ("600","602"):
            b+=int(t%8==int(s[-1]))
        n-=int(z==0 and t%2==1 and t%4 in params[-2])
    return L+8,min(4,b),c,n,mark,loss,s.startswith("60")


@cache
def cell(z,caps,a,b,c,n,mark,loss,trim):
    if loss>=0:
        assert mark==z
        return shortened(z,caps,a,b,c,n,loss)
    H,F,P,C=halves.bound(mark,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if a>800 and trim:
        assert z==0 and a==888 and n==b==0
        P*=Q(112,200)
    return H,F,P,C


def request(key,code,c):
    _,z,l,u=key[:4]
    row=prev.request(key,code,c)
    if z or not code[11].startswith("60") or l==1 or u%2==0:return (1,),row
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
