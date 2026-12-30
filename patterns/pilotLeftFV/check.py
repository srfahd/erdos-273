"""Diagnostic only. Six trial lists for a common digit with 270 by 30."""
from functools import cache
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from exteriorFV import check as prev
Q,t,core,cut,six=prev.Q,prev.t,prev.core,prev.cut,prev.six
tags="ABCDEF"
code_for=prev.code_for


def allowed(m,r,code,u,c):
    case=code[-2]
    if m==270:return r%6==0
    if m==336 and case in "BF":return r%48==4
    if m==352 and case in "CF":return r%16==6
    if m==240 and case in "DEF":return r%6==0 and r%16==(8 if case=="D" else 6)
    return prev.allowed(m,r,(*code[:-2],"199" if case=="A" else "300",code[-1]),u,c)


def position(z,t,j,k,params):
    case=params[-2]
    a,b,c,_,_=prev.position(z,t,j,k,(*params[:-2],"199" if case=="A" else "300",params[-1]))
    a+=200*int(z==0 and case in "DEF" and t%8==(4 if case=="D" else 3))
    b+=int(z==1 and case in "BF" and t%8==2)
    c+=int(case in "CF" and t==3)
    omit=z==0 and j==0
    s=40*(1+t%2) if omit else 0
    return a+200*omit-s,b,c,s,omit,t%2,case


def reduction(case,z,d,odd):
    minimum=200+240*(z==0)+odd*(40+200*(z==0))+8*(case!="A")
    return (1-z+odd) if d<=minimum else 0


@cache
def cell(z,caps,a,b,c,s,omit,odd,case):
    d,e,f=caps
    assert b+1+z<=6
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    if a>=1000:
        assert omit
        return Q(max(0,800-d),1000-d),(Q(),)*8,Q(),credit
    if omit:
        return (*prev.base.cell(z,caps,a,b,c,True)[:3],credit)
    r=reduction(case,z,d,odd)
    if not r:return prev.base.cell(z,caps,a,b,c,False)
    return prev.cell(z,caps,a,b,c,0,False) if a<640 or odd else single(caps,a,b,c)


def single(caps,a,b,c):
    assert a in (640,648)
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    U=Q(1000-a,1000-d)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(6-b))
    loss=v*Q(4,5)*(V-Y)
    def high(i,j,k):
        x=Q(1) if i else (U-v)/(1-v)
        y=Q(1) if j else (V-r)/(1-r)
        xy=x*y if i or j else max(Q(),x*y-loss/((1-v)*(1-r)))
        return xy if k else xy*(W-w)/(1-w)
    return 1-U,tuple(high(*bits) for bits in six.bits3),(U*V-loss)*W,Q()


def request(k,code,cut):
    _,z,l,u,d,e,f,order=k
    job,strip,delta=prev.base.prev.x.request(k,code,cut)
    assert not strip and not delta
    assert z>=2 or l>=2
    return z,(reduction(code[-2],z,d,u%2) if z<2 else 0),job


@cache
def price(req):
    z,r,job=req
    if z:return prev.price(req)
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    rows=[]
    try:
        for j,w in ((1,5),(2,1)):
            for power,n in ((1,4-r),(2,r)):
                if not n:continue
                core.mixed[70]=(1,j,power,1,0)
                rows.append((w*n,core.task(job)))
    finally:
        core.mixed[70]=old
    return {m:(sum(w*v[m] for w,v in rows)+23)//24 for m in core.mixed}


def install():
    prev.install()
    if "--fast" in sys.argv:
        from spot240 import four
        core.task=four.accelerate
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request

def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(tags)
    return {t:data[t] for t in tags}


def run(tag,bounds,cert):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in keys}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    add=credit*10**15//sum(v for k,v in keys)
    print(tag,count,val,add,val+add,flush=True)
    return val+add


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base credit margin")
    results=[run(tag,bounds,cert) for tag,cert in weights().items()]
    print("positive",sum(x>0 for x in results),"of",len(results))
