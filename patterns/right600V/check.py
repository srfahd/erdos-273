"""270 in region 1, common digit of 60 and 600 outside both regions."""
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


def stages(a,q):
    if q<=1:return ("6089",)
    hs="0139" if a=="012" else "01239"
    return ("6083",)+tuple("60"+h+"1" for h in hs)


tags=tuple(f"{a}-{q}-{s}" for a in ("012","013") for q in range(4)
           if (a,q)!=("012",2) for s in stages(a,q))


def code_for(tag):
    a,q,s=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),s)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,s=code[10:12]
    if m==88:return r%8==2*q
    if m in (240,336,420):return r%6 in (0,4)
    if m==600:return r%6 not in (0,4)
    if m in (250,280):return r%2==0
    if m in (270,330,378):return r%6==4
    if m==112 and s[2]!="8":
        return r%2==1 if s[2]=="9" else r%16==2*int(s[2])
    if m==198 and s[3]!="9":
        return (r%6==4)==(s[3]=="1")
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,s=params[3:5]
    y,h,v=k if z else (9,9,9)
    L+=8+200*(z==1 and j==y)
    b+=int(z==1 and j==v)+int(s[2] in "02" and t%8==int(s[2]))
    c+=int(t%4==q)+int(z==1 and j%3==h)
    n=1+e-int(z==0 and t%2 and t%4 in params[-2])
    return L,min(4,b),c,n


@cache
def cell(z,caps,a,b,c,n):
    H,F,P,C=halves.bound(z,caps,a,b,c,n,z==1 and base.paired(caps[1]))
    if a>800:
        assert z==b==n==0 and a==888
        P*=Q(112,200)
    return H,F,P,C


def choices(s):
    for y in (0,1):
        for h in ((0,1,2) if s[3]=="1" else (9,)):
            if not y and h==2:continue
            for v in (0,1,2,y+3):
                yield y,h,v


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=choices(code[11]) if z else (9,)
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
