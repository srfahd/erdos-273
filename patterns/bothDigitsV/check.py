"""Overlaps in region 1 when it contains both 180 and 270."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low600V import check as trial
from meet270T import check as empty
from low600V.check import base,prev,core,six,cut,price,request,raw,Q


domains=tuple(f"{a}-{q}" for a in ("012","013") for q in range(4) if (a,q)!=("012",2))
tags=tuple(t+"-"+p+rel for t in domains for p in "TUGBFQC" for rel in "SD" if p!="C" or rel=="S")


def certificates():
    weights=base.certificates(here,domains+("013-3-T",))
    return {t:weights["013-3-T" if t.startswith("013-3-T") else t[:5]] for t in tags}


def code_for(tag):
    a,q,k=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),k)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,p=code[10:12]
    if m==88:return r%8==2*q
    if m in (112,280):return r%4==0
    if m==180:return r%12==10
    if m==250:return r%2==0
    if m==270:return r%6==4
    if m in (198,330,378,396,462):return r%6==4
    if m==240:return r%6 in (0,4)
    if m==336:return r%12 in (0,4)
    if m==420:return r%12 in (0,4,10)
    if m==600:return r%12 in (0,6,10)
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,p=params[3:5]

    y,h,v,r=k if z else (0,0,9,9)
    X=z==1 and t%2==1 and j%3==h
    Y=z==1 and j==y
    a=L+8+200*X+200*Y
    b+=int(z==1 and j==v)
    c+=int(t%4==q)+int(z and j%3==r)
    n=1+e-int(z==0 and t%2 and t%4 in params[-2])
    s=0
    if p[0]=="F" and X:s=40
    if p[0]=="Q" and X and t%4==1:s=200
    if p[0]=="T" and Y and t%2:s=40
    if p[0]=="U" and Y and t%4==1:s=200
    if p[0]=="C" and X and Y:s=200
    if p[0]=="G" and X or p[0]=="B" and Y:s=-1
    return a-max(0,s),b,c,n,s


@cache
def cell(z,caps,a,b,c,n,s):
    if not z:return trial.cell(z,caps,a,b,c,n,s)
    if s<0:return empty.cell(z,caps,a,b,c,n,2)
    H,F,P,C=raw(z,caps,a,b,c,n)
    d=caps[0]
    return H,F,P,C+Q(max(0,a+s-d)-max(0,a-d),1000-d)


def choices(p):
    return tuple((y,h,v,r) for y in (0,1) for h in range(3)
                 if (y==h)==(p[-1]=="S") for v in (0,1,2,y+3)
                 for r in (range(3) if p[0]=="T" else (9,)))


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=choices(code[11])
    rows=[six.one(z,l,u,caps,code[7:],k) for k in (ks if z else (9,))]
    assert all(r[0]==rows[0][0] for r in rows)
    bands=rows[0][0]
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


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
    cert=certificates()
    print("case tests grouped base credit margin")
    for tag in tags:
        row=run(tag,cert[tag],bounds)
        print(*row,flush=True)
        assert row[-1]>0
