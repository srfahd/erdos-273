"""Rule out the digit of 40 at 150 when 240 lies in quarter three."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low112T import check as first
base,prev,six,cut=first.base,first.prev,first.six,first.cut
from fractions import Fraction as Q
from functools import cache
from union198T import check as joint
core=base.core
raw=first.raw
tags=("1",)+tuple(f"{r}{h}{x}" for r in (0,3) for h in (0,1) for x in "01X")


def code_for(tag):
    code=first.code_for(tag)
    return code[:-2]+(tag,)+code[-2:]


def allowed(tag,m,r,code,u,c):
    if m==180:return r%12 not in (4,6)
    if m==240:return r%6==0 and r%16==6
    if m==88:return r%8==2*int(tag[0])
    if m==112:return r%(16 if tag[0]=="3" else 4)==0
    if m==280:return r%4==0
    if m in (336,462):return r%6==4
    if m==396 and len(tag)>1:return r%6==4 and r%4==2*int(tag[1])
    return first.allowed(tag,m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,c,n=first.position(z,t,j,k,params[:3]+params[-2:])
    tag=params[3]
    X=z==0 and t%8==3
    Y=z==0 and j==0
    L+=200*X
    if z==1 and len(tag)>1 and tag[-1]!="X" and j%3==int(tag[-1]):
        c+=1+int(t%2==int(tag[1]))
    c+=int(t%4==int(tag[0]))
    b=min(4,b+int(tag[0]=="3" and t%8==0))
    if z==0 and t%2:n=0
    s=40*int(X)+40*int(Y and t%4==3)
    return L,b,c,n,s


@cache
def cell(z,caps,a,b,c,n,s):
    u=a-s
    if s:assert u>=800
    H,F,P,C=raw(z,caps,u,b,c,n)
    if u>800:
        assert z==b==n==0 and u in (848,1008,1048)
        if u>=1000:
            F,P=(Q(),)*8,Q()
        else:
            P*=Q(1000-u,200)
    return H,F,P,C+Q(s,1000-caps[0])


def selector(tag,z,l,u):
    if tag.endswith("X") and z==1 and l>=2 and u%2==int(tag[1]):
        return 198,396,2


def request(key,code,c):
    _,z,l,u=key[:4]
    pair,row=joint.request(selector,code[10],key,code,c)
    drop=z==0 and l>=2 and u%2==1
    if drop:
        assert not pair
        missing,depths,(shape,caps,order,bands)=row
        perm=tuple(m for m in order if m!=70)+(70,)
        row=missing,depths,(shape,caps,perm,bands)
    return drop,pair,row


def price(req):
    drop,pair,row=req
    if drop:return base.price(row)|{70:0}
    return joint.price((pair,row))


def install():
    first.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        base.core.task=accelerate
    six.positions=position
    six.cell=cell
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
    grouped=sum(210 not in missing and base.paired(job[1][1]) for _,_,(missing,depth,job) in req)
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
