"""Exclude the progression of 42 at 240 when 270 lies there."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low600V import check as trial
from charge462V.check import cell as strong
from low600V.check import base,prev,core,six,cut,price,request,raw,Q


from fifth180V import weighted3
tags=tuple(f"{a}-3-{e}" for a in ("012","013") for e in range(4))


def certificates():
    return base.certificates(here,tags)


def code_for(tag):
    a,q,k=tag.split("-")
    k="8E009"+k
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),k)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,p=code[10:12]
    if m==88:return r%8==2*q
    if m==112:return r%4==0 if p[0]=="8" else r%16==2*int(p[0])
    if m==396 and p[1]!="U":return r%12==(4 if p[1]=="A" else 10)
    if m==280:return r%4==0 if p[4]=="9" else r%8==2*int(p[4])
    if m==180:return r%12==0
    if m==250:return r%2==0
    if m==270:return r%6==4
    if m in (198,330,378,396,462):return r%6==4
    if m==240:return r%6==4 and r%16==2*int(p[5])
    if m==336:return r%12 in (0,4)
    if m==420:
        if p[2:4]=="92":return r%12 in (0,4,10)
        return r%12==4*int(p[2])+6*int(p[3])
    if m==600:return r%12 in (0,6,10)
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,p=params[3:5]

    y,v,H,r,s=k if z else (9,9,9,9,9)
    X=z==0 and t%2==0 and j%3==0
    Y=z==1 and j==y
    a=L+8+200*X+200*Y
    if z==1:a=min(800,a+200*(t%8==int(p[5])))
    b+=int(z==1 and j==v)+int(t%8==int(p[0]))
    b=min(4,b)
    c+=int(t%4==q)+int(z and j%3==r)
    c+=int(z and t%2==H and j%3==s)
    n=1+e-int(z==0 and t%2 and t%4 in params[-2])
    n+=int(t%4==int(p[4]))+int(z==int(p[2]) and t%2==int(p[3]))
    return a,b,c,min(n,6-b),0


@cache
def cell(z,caps,a,b,c,n,s):
    if not z:return trial.cell(z,caps,a,b,c,n,s)
    assert a<=800
    return strong(z,caps,a,b,c,n,s)


def choices(p):
    def active(h,r,s):
        return dict(U=True,A=h==0,B=h and r==s,C=h and r!=s and r*s>0,
                    D=h and r!=s and r*s==0,E=h and r!=s,F=h)[p[1]]
    return tuple((y,v,h,r,s) for y in (0,1) for v in (0,1,2,y+3)
                 for h in range(2) for r in range(3) for s in range(3) if active(h,r,s))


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
    weighted3.install(core)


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
