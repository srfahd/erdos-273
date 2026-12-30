"""When 180 and 270 lie with 30, locate the half of 240."""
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

suffixes=("88A","80C","80H","81B","01C","21C","01D","21D")
def branches(digit):
    if digit=="D":return suffixes
    return tuple(x for x in suffixes if x!="81B")+("01B","21B")


tags=tuple(f"{a}-3-{digit}{h}{x}" for a in ("012","013") for digit in "DF"
           for x in branches(digit) for h in (0,1))


def weight_key(t):
    x=t[-3:]
    if t[6]=="F" and (x[-1] in "BC" and x[1]=="1" or t[:3]=="013" and x=="21D"):
        return t[:3]+"-F"+x
    return t[:3]+"-"+x


def certificates():
    weights=base.certificates(here,tuple(dict.fromkeys(map(weight_key,tags))))
    return {t:weights[weight_key(t)] for t in tags}


def code_for(tag):
    a,q,k=tag.split("-")
    code=prev.code_for("111-"+a+"-0123")
    return code[:-2]+(int(q),k)+code[-2:]


def allowed(tag,m,r,code,u,c):
    q,p=code[10:12]
    if m==88:return r%8==2*q
    if m==112 and p[2]!="8":return r%16==2*int(p[2])
    if m in (112,280):return r%4==0
    if m==180:return r%12==0
    if m==396 and p[3]!="8":return r%12==4+6*int(p[3])
    if m==250:return r%2==0
    if m==270:return r%6==0
    if m in (198,330,378,396,462):return r%6==4
    if m==240:return r%6==0 and r%16==(2 if p[-1]=="A" else 6)
    if m==336:return r%12 in (0,4)
    if m==420:return r%12 in (0,4,10)
    if m==600:return r%12 in (0,6,10)
    return prev.allowed(m,r,code[:10]+code[-2:],u,c)


def position(z,t,j,k,params):
    L,b,(c,e)=prev.position(z,t,j,k,params[:3]+params[-2:])
    q,p=params[3:5]
    v,r,s=k if z else (9,9,9)
    a=L+8+200*(z==j==0)+200*(not z and t%2==0 and j%3==int(p[1]))
    a+=200*(z==0 and t%8==(1 if p[-1]=="A" else 3))
    c+=int(z==1 and j%3==r)+int(z and t%2==int(p[3]) and j%3==s)
    b+=int(z==1 and j==v)+int(t%8==int(p[2]))
    c+=int(t%4==q)
    n=1+e-int(z==0 and t%2 and t%4 in params[-2])
    saved=0
    if not z and j==0:
        if p[0]=="D" and t%4==1:saved=200
        if p[0]=="F" and t%4!=1:saved=40*((t%4 in params[-2])+(t%4==3))
    return a-saved,min(4,b),c,n,saved


@cache
def cell(z,caps,a,b,c,n,s):
    if not z:
        H,F,P,C=raw(z,caps,a,b,c,n)
        d=caps[0]
        if s:C+=Q(max(0,a+s-d)-max(0,a-d),1000-d)
        if a>=1000:
            assert b==0 and n<=1
            return H,(Q(),)*8,Q(),C
        if a>800 and not b:
            assert n<=1
            P*=Q(1000-a,200)
        return H,F,P,C
    return strong(z,caps,a,b,c,n,s)


def choices(p):
    def active(r,s):
        if p[-1]=="B":return r==s
        if p[-1]=="C":return r!=s and r*s>0
        if p[-1]=="D":return r!=s and r*s==0
        if p[-1]=="H":return r==s or r*s==0
        return True
    return tuple((v,r,s) for v in range(3) for r in range(3)
                 for s in (range(3) if p[3]!="8" else (9,)) if active(r,s) and next((x for x in (v,r,s) if x in (1,2)),1)==1)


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
