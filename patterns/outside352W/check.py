"""The quarter of 352 with 70, 270 and 280 on a common digit."""
from functools import cache
from math import gcd
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from narrow240W import check as m
core,cut,Q,t=m.core,m.cut,m.Q,m.t
labels=990,1050,2970,4950,14850
tags=("9909","0919")+tuple(k+s for k in "24" for s in ("019","110","111","112"))
assert all(2**a*3**b*5**h*7**i*11**j==n and (h,i,j) in ((2,1,0),(1,0,1),(2,0,1))
           for n in labels for a,b,h,i,j in [core.mixed[n]])


def code_for(tag):
    assert tag in tags
    code=m.m.first.code_for("L30"+tag[0])
    return (*code[:-2],tuple(map(int,tag[1:])),("D",8,3),*code[-2:])


def allowed(n,a,code,u,c):
    y,h,w=code[-4]
    if n==280:return a%4==0
    if n==396:return a%12==4+6*h
    return m.allowed(n,a,code,u,c)


def position(z,t,j,k,params):
    y,h,w=params[-4]
    a,b,c,s,width=m.position(z,t,j,k,params)
    return a,b,c+int(z and j%3==y)+int(z and t%2==h and j%3==w),s,width


@cache
def rates(z,caps,a,b,c,width):
    d,e,f=caps
    assert a<=888 and (not z or a<=800) and b<=5 and c<=5
    v=Q(200,1000-d)
    U=min(Q(1),Q(1000-min(a,800),1000-d))
    T=min(U,2*v) if z else Q(width,1000-d)
    assert 0<v<=U and (z or d<=448<=a)
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    initial=C(0)*(B(0)*U+T*(B(1)-B(0)))+z*B(0)*v*(C(1)-C(0))
    def extra(n):
        h,i,j=core.mixed[n][2:]
        w=v/5**(h-1)
        if i:
            p=min(w,T)
            return C(0)*(p*(B(2)-B(1))+(w-p)*(B(1)-B(0)))
        return B(0)*w*(C(z+1)-C(z))
    return initial,tuple(extra(n) for n in labels)


@cache
def cell(z,caps,a,b,c,s,width):
    assert s==0
    H,high,pure,_=m.cell(z,caps,a,b,c,s,width)
    return H,high,pure,rates(z,caps,a,b,c,width)[0]


def request(k,code,cut):
    return "T" if not k[1] else "-",m.m.prev.request(k,code,cut)


@cache
def price(row):
    how,data=row
    if how=="-":return m.m.prev.price(data)
    z,(job,flag,delta),extra=data
    assert not z and not flag and not delta and extra is None
    old=core.mixed[70],core.mixed[280]
    assert old==((1,0,1,1,0),(3,0,1,1,0))
    try:
        def endpoint(a):
            core.mixed[70]=(1,a,1,1,0)
            core.mixed[280]=(3,a,1,1,0)
            return core.task(job)
        A,B=endpoint(1),endpoint(2)
        return {n:(5*A[n]+B[n]+5)//6 for n in A}
    finally:
        core.mixed[70],core.mixed[280]=old


def install():
    m.install()
    t.prev.positions=position
    t.prev.cell=cell
    core.allowed=allowed
    core.request=request


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)==set(t[0] for t in tags)
    return {t:data[t[0]] for t in tags}


def charges(keys,code):
    result={n:[Q() for i in range(gcd(n,864))] for n in labels}
    for x in range(0,864,2):
        z=x%3
        if z==2:continue
        a,b,c,_,width=position(z,x//2%16,x%27//3,0,code[14:])
        for (_,reg,l,u,d,e,f,order),v in keys:
            if z!=reg or x%(1<<l)!=2*u:continue
            for n,p in zip(labels,rates(z,(d,e,f),a,b,c,width)[1]):
                result[n][x%len(result[n])]+=v*p/864
    return result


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
