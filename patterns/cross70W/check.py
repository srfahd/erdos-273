"""Simultaneous shortening at 3 and 5 for 70, 100 and 270 on one digit."""
from pathlib import Path
from functools import cache
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from lift270W import check as base
from spot240.four import accelerate
core,prev,Q,t,cut=base.core,base.prev,base.Q,base.t,base.cut

tags=("o99","i00","i02","i04","i19","i29","i30","i32","i34","i49","i70","i72","i74")


def code_for(tag):
    assert tag in tags
    code=base.first.code_for("L30"+tag[-1])
    return (*code[:-2],tag,*code[-2:])


def allowed(n,r,code,u,c):
    if n==240:
        e=int(code[-3][1])
        return r%6==0 and (e==9 or r%16==2*e)
    return base.allowed(n,r,code,u,c)


def position(z,t,j,k,params):
    tag=params[-3]
    a,b,c=base.first.position(z,t,j,k,params)
    if tag[0]=="i" and t==3:c+=1
    if not z and t%8==int(tag[1]):a+=200
    s=40*int(z==j==0 and t%2)
    return a-s,b,c,s,bool(t%2),z==0==j


@cache
def cell(z,caps,a,b,c,s,fractional,on):
    if not on:return base.cell(z,caps,a,b,c,s,fractional)
    d,e,f=caps
    assert z==0 and d<=448<=a
    H=Q(min(a,800)-d,1000-d)
    B,C=(Q(max(0,1000*n-p*k),p*(1000-k)) for n,p,k in ((b,7,e),(c,11,f)))
    alpha=[1-Q(1000,p*(1000-k)) for p,k in zip((5,7,11),caps)]
    assert min(alpha)>0
    high=tuple(core.prod(1 if i else 1-width/v for i,width,v in zip(bits,(H,B,C),alpha))
               for bits in t.prev.bits3)
    pure=(1-H)*(1-B)*(1-C)
    assert 0<=pure<=1 and all(0<=v<=1 for v in high)
    return H,high,pure,Q(s+max(0,a-1000),1000-d)


@cache
def strips(l,u,caps,code):
    v=Q(200,1000-caps[0])
    pairs=[]
    for q in range(u,8,2**(l-1)):
        entry=position(1,q,0,0,code)
        U=1-cell(1,caps,*entry)[0]
        T=min(U,9*v/5 if q%2 else 2*v)
        assert v<=T<=U
        pairs.append((1-T,U-T))
    def matrix(k):
        ordered=sorted((x[k] for x in pairs),reverse=bool(k))
        row=tuple(core.band(ordered,a) for a in range(1,5))
        return prev.prev.correct((row,row),l)
    return matrix(0),matrix(1)


def request(key,code,cut):
    _,z,l,u=key[:4]
    return int(z==0 and l>=2 and u%2),prev.request(key,code,cut)


@cache
def price(req):
    r,arg=req
    z,(job,flag,delta),extra=arg
    if z:return prev.price(arg)
    assert not flag and not delta and extra is None
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        def quotes(n):
            core.mixed[70]=(1,1,n,1,0)
            full=core.task(job)
            core.mixed[70]=(1,2,n,1,0)
            short=core.task(job)
            return {k:5*full[k]+short[k] for k in full}
        left=quotes(1)
        right=quotes(2) if r else left
        return {k:(3*left[k]+right[k]+23)//24 for k in left}
    finally:
        core.mixed[70]=old


def install():
    base.install()
    t.prev.positions=position
    t.prev.cell=cell
    prev.strips=strips
    core.allowed=allowed
    core.request=request
    if "--fast" in sys.argv:core.task=accelerate


def source(tag):
    if tag=="o99":return "o"
    if tag[1]=="0":return "4"
    return tag[1]


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(map(source,tags))
    return {tag:data[source(tag)] for tag in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    req={request(k,code,cut) for k,v in tests}
    jobs={r:price(r) for r in req}
    count,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    assert len(tests)==count
    credit=saving*10**15//sum(v for k,v in tests)
    return count,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
