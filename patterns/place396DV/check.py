"""Locate 396 using the joint thirds of 198 and 378 and three conditions at 11."""
from collections import Counter
from math import gcd
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fourOddDV import check as m
from zone198DV.check import cell
core,t,cut,six,Q=m.core,m.t,m.cut,m.six,m.Q
from end0BCDV import check as union
price=union.price
labels=660,880,1320
assert [core.mixed[n] for n in labels]==[(2,1,1,0,1),(4,0,1,0,1),(3,1,1,0,1)]


def positions(prefix):
    d=prefix[1]
    for y in ('012' if d=='C' else '01'):
        for u in ('0312' if d=='B' else '0142' if d=='C' else '012'):
            if d!='C' and y+u=='02':continue
            yield prefix+y+u


cases=tuple(tag for prefix in m.tags for tag in positions(prefix))
assert len(cases)==len(set(cases))==116


def code_for(tag):
    a=m.code_for(tag[:4])
    return (*a[:14],*map(int,tag[4:]),*a[14:])


def position(z,t,j,k,params):
    y,u=params[:2]
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[2:])
    if z:
        b+=int(j==u)
        c+=int(j%3==y)
    return a,b,c,s,omit,large


def allowed(n,a,code,u,c):
    if n in (198,378,462):return a%6==4
    if n==396:return a%6!=4
    return m.allowed(n,a,code,u,c)


def request(k,code,c):
    return 2*int(k[1]==1 and code[15]%3!=0),m.request(k,code,c)


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed
    core.request=request


def source(tag):
    return m.source(tag[:4])


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


@cache
def rate(a,b,c,d,e,f):
    v=Q(200,1000-d)
    assert 0<v<=min(Q(1),Q(1000-a,1000-d))
    B=Q(max(0,b*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    return v*B*(C(2)-C(1))


def fees(keys,code):
    charges=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,s,omit,large=position(1,i,j,0,code[14:])
                assert not omit and large and not s and b<=5 and c<=4
                charges[i%8]+=w*rate(a+8,b,c,d,e,f)
    def cost(n,r):
        if (r-4)%gcd(6,n):return Q()
        period=gcd(n,16)//2
        return sum(charges[i] for i in range(r//2%period,8,period))
    return {n:{r:cost(n,r)*Q(1,864) for r in range(gcd(n,144))
               if allowed(n,r,code,None,cut)} for n in labels}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    charges=fees(keys,code)
    gains=[]
    def report(prices,w,g):
        assert w==total
        for n in labels:
            original={r:Q(prices[n][r],core.S) for r in charges[n]}
            best=max(original.values())
            other=max([Q()]+[value-charges[n][r] for r,value in original.items()])
            assert best>=other
            gains.append((best-other)*10**15//w)
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(gains)==len(labels)
    return n,val,credit,*gains,val+credit+sum(gains)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit",*labels,"margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
