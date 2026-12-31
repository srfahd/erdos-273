"""Parity of 400 under the placement of 280 and the triple."""
from collections import Counter
from math import gcd
from functools import cache
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as prev
core,t,cut,six,Q,m=prev.core,prev.t,prev.cut,prev.six,prev.Q,prev.m
request,price,position,cell=prev.request,prev.price,prev.position,prev.pair.cell
cases,code_for=prev.cases,prev.code_for


def allowed(n,a,code,u,c):
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==400:return a%2==1
    return prev.allowed(n,a,code,u,c)


def install():
    prev.pair.install()
    core.allowed=allowed


def source(tag):
    if tag=='1DL01021':return tag
    if tag[0]=='3' and tag[7]=='1' and tag[4]!=tag[6]:
        return m.source(tag[:4])+'H'
    return m.source(tag[:4])+tag[7]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


labels=660,880,1050,1320
assert [core.mixed[n] for n in labels]==[
    (2,1,1,0,1),(4,0,1,0,1),(1,1,2,1,0),(3,1,1,0,1)]


@cache
def rates(a,b,c,d,e,f):
    v=Q(200,1000-d)
    W=Q(200-min(160,max(0,d-a)),1000-d)
    assert 0<v/5<=W<=v<=min(Q(1),Q(1000-a,1000-d))
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    return v*B(0)*(C(2)-C(1)),v/5*C(0)*(B(3)-B(2))


def fees(keys,code):
    charges=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,s,omit,large=position(1,i,j,0,code[14:])
                assert not omit and large and not s and b<=5 and c<=5
                extra11,extra7=rates(a+8,b,c,d,e,f)
                charges[i%8]+=w*extra11
                charges[8]+=w*extra7
    def cost(n,r):
        if (r-4)%gcd(6,n):return Q()
        if n==1050:return charges[8]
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
