"""Five additional prices for a fractional mark and a union of two digits."""
from functools import cache
from math import gcd
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from cross70W import check as cross
from restrict70W import check as parent
from spot240.four import accelerate
core,cut,Q,t=cross.core,cross.cut,cross.Q,cross.t
allowed=cross.allowed
tags=("o39","i30","i32","i34","i70","i72","i74")
labels=420,630,990,1050,2970
assert all(2**a*3**b*5**h*7**i*11**j==n and (h,i,j) in ((1,1,0),(2,1,0),(1,0,1))
           for n in labels for a,b,h,i,j in [core.mixed[n]])


def code_for(tag):
    assert tag in tags
    code=parent.first.code_for("L30"+tag[-1])
    return (*code[:-2],tag,*code[-2:])


def position(z,t,j,k,params):
    return cross.position(z,t,j,k,params)[:4]+(160,)


@cache
def rates(z,caps,a,b,c):
    d,e,f=caps
    assert a<=848 and (not z or a<=800) and b<=5 and c<=4
    v=Q(200,1000-d)
    U=min(Q(1),Q(1000-min(a,800),1000-d))
    T=min(U,2*v) if z else 4*v/5
    W=Q(200-min(160,max(0,d-a)),1000-d)
    assert 0<v/5<=W<=v<=U
    assert (z and v<=T<=U) or (not z and W==v)
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    initial=C(0)*(B(0)*U+T*(B(1)-B(0)))+z*B(0)*v*(C(1)-C(0))
    def extra(m):
        h,i,j=core.mixed[m][2:]
        if i:
            w=W if h==1 else v/5
            width=min(w,T)
            return C(0)*(width*(B(2)-B(1))+(w-width)*(B(1)-B(0)))
        return B(0)*v*(C(z+1)-C(z))
    return initial,tuple(extra(m) for m in labels)


@cache
def cell(z,caps,a,b,c,s,width):
    H,high,pure,credit=parent.cell(z,caps,a,b,c,s,width)
    return H,high,pure,credit+rates(z,caps,a,b,c)[0]


def request(key,code,cut):
    return key[1]==0,parent.prev.request(key,code,cut)


@cache
def price(row):
    how,arg=row
    if not how:return parent.prev.price(arg)
    z,(job,flag,delta),extra=arg
    assert not z and not flag and not delta and extra is None
    old=core.mixed[70]
    assert old==(1,0,1,1,0)
    try:
        regular=core.task(job)
        core.mixed[70]=(1,0,2,1,0)
        virtual=core.task(job)
        return {k:(3*regular[k]+virtual[k]+3)//4 for k in regular}
    finally:core.mixed[70]=old


def install():
    parent.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request
    if "--fast" in sys.argv:core.task=accelerate


def charges(keys,code):
    result={n:[Q() for i in range(gcd(n,864))] for n in labels}
    for x in range(0,864,2):
        z=x%3
        if z==2:continue
        a,b,c=position(z,x//2%16,x%27//3,0,code[14:])[:3]
        for (_,reg,l,u,d,e,f,order),v in keys:
            if z!=reg or x%(1<<l)!=2*u:continue
            for n,p in zip(labels,rates(z,(d,e,f),a,b,c)[1]):
                result[n][x%len(result[n])]+=v*p/864
    return result


def source(tag):
    return tag[0]+tag[1]+("2" if tag[2]=="2" else "9")


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(map(source,tags))
    return {tag:data[source(tag)] for tag in tags}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    fees=charges(keys,code)
    gains=[]
    def report(prices,w,g):
        assert w==total
        for n in labels:
            a,b=core.mixed[n][:2]
            d=gcd(n,144)
            assert gcd(n,864)==2**a*3**b and len(fees[n])%d==0
            P={y:Q(prices[n][y],core.S) for y in range(d) if allowed(n,y,code,None,cut)}
            old=max(P.values())
            new=max([Q()]+[p-min(fees[n][y::d]) for y,p in P.items()])
            assert old>=new
            gains.append((old-new)*10**15//w)
    count,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert count==len(keys) and len(gains)==len(labels)
    return count,val,credit,*gains,val+credit+sum(gains)


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit",*labels,"margin")
    for tag,cert in weights().items():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
