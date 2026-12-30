"""Joint sixteenths of 352 and eighths of 112 and 336 when 270 lies with 30."""
from functools import cache
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from low600V import check as trial
from low600V.check import base,prev,core,six,cut,price,request,raw,Q

from charge462V.check import cell as strong
from fifth180V import weighted3


tags=tuple((here/"cases.txt").read_text().split())


def certificates():
    def key(t):
        return t if t=="013-3-D021D93" else t[:6]+t[8:]
    lists=base.certificates(here,set(map(key,tags)))
    return {t:lists[key(t)] for t in tags}


def code_for(tag):
    a,q,k=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),k)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,p=code[10:12]
    if m==88:return r%8==2*q
    if m==112:return r%16==2*int(p[2])
    if m==280:return r%4==0
    if m==180:return r%12==0
    if m==396:return r%12==4+6*int(p[3])
    if m==250:return r%2==0
    if m==270:return r%6==0
    if m in (198,330,378,396,462):return r%6==4
    if m==240:return r%12==0
    if m==352:return r%16==6 if p[6]=="3" else r%8!=6
    if m==336:return r%12==4 and (p[5]=="9" or r%16==2*int(p[5]))
    if m==420:return r%12 in (0,4,10)
    if m==600:return r%12 in (0,6,10)
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,p=params[3:5]
    v,r,s=k if z else (9,9,9)
    a=L+8+200*(z==j==0)+200*(not z and t%2==0 and j%3==int(p[1]))
    c+=int(z==1 and j%3==r)+int(z and t%2==int(p[3]) and j%3==s)
    b+=int(z==1 and j==v)+int(t%8==int(p[2]))
    b+=int(z==1 and t%8==int(p[5]))
    c+=int(t%4==q)+int(p[6]=="3" and t==3)
    n=1+e-int(z==0 and t%2 and t%4 in params[-2])
    saved=0
    if not z and j==0:
        if p[0]=="D" and t%4==1:saved=200
        if p[0]=="F" and t%4!=1:saved=40*((t%4 in params[-2])+(t%4==3))
    return a-saved,min(4,b),c,n,saved


@cache
def cell(z,caps,a,b,c,n,s):
    if not z and b>0:
        H,F,P,C=raw(z,caps,a,b,c,n)
        d=caps[0]
        if s:C+=Q(max(0,a+s-d)-max(0,a-d),1000-d)
        return H,F,P,C
    if not z:return trial.cell(z,caps,a,b,c,n,s)
    return strong(z,caps,a,b,c,n,s)


def choices(p):
    def active(r,s):
        if p[4]=="B":return r==s
        if p[4]=="C":return r!=s and r*s>0
        if p[4]=="D":return r!=s and r*s==0
        if p[4]=="H":return r==s or r*s==0
        raise ValueError(p)
    return tuple((v,r,s) for v in range(3) for r in range(3)
                 for s in range(3) if active(r,s) and next((x for x in (v,r,s) if x in (1,2)),1)==1)


@cache
def one(z,l,u,caps,params,k):
    return six.one(z,l,u,caps,params,k)


@cache
def envelope(z,l,u,caps,code):
    if z>=3:
        return ((Q(),)*4,)*2,{},{},Q()
    ks=choices(code[11])
    # Keep only the digits used in this region for the cache.
    p=code[11]
    key="D0"+p[2:4]+"U"+p[5:] if z else p[:3]+"8A9"+p[6:]
    params=code[7:11]+(key,)+code[-2:]
    rows=[one(z,l,u,caps,params,k) for k in (ks if z else (9,))]
    assert all(r[0]==rows[0][0] for r in rows)
    bands=rows[0][0]
    if l==4:
        bands=tuple(row[:2]+(row[3],)*2 for row in bands)
    def upper(i):
        return {key:max(row[i][key] for row in rows) for key in rows[0][i]}
    return bands,upper(1),upper(2),min(row[3] for row in rows)


def install():
    base.install()
    if "--fast" in sys.argv:
        from spot240.four import accelerate
        core.task=accelerate
    weighted3.install(core)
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
