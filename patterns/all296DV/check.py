"""Individual increments at 7 and 11 before compression of the physical cells."""
from collections import Counter
from functools import cache
from math import gcd
from pathlib import Path
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from tripleDV import check as m
core,cut,Q=m.core,m.cut,m.Q
fixed=(22,28,42,66,70,88,112,126,198,210,330,378,396)
labels=tuple(sorted(n for n,(_,_,h,b,c) in core.mixed.items()
                    if bool(b)!=bool(c) and n not in fixed))
types=tuple(sorted({core.mixed[n][2:] for n in labels}))
scale=10**24
assert len(labels)==296 and sum(n%5==0 for n in labels)==193
assert all(2**a*3**b*5**h*7**i*11**j==n for n in labels
           for a,b,h,i,j in [core.mixed[n]])


@cache
def rates(a,b,c,d,e,f):
    assert 0<=a<=800 and 0<=b<=5 and 0<=c<=6
    v=Q(200,1000-d)
    W=Q(200-min(160,max(0,d-a)),1000-d)
    U=min(Q(1),Q(1000-a,1000-d))
    assert 0<v/5<=W<=v<=U
    B=lambda p:Q(max(0,(b+p)*1000-7*e),7*(1000-e))
    C=lambda p:Q(max(0,(c+p)*1000-11*f),11*(1000-f))
    def calc(h,i,j):
        w=U if not h else W if h==i==1 else v/5**(h-1)
        if i:
            q=Q(1,7**(i-1))
            p=min(w,W)
            return C(0)*(p*(B(2+q)-B(2))+(w-p)*(B(q)-B(0)))
        q=Q(1,11**(j-1))
        p=min(w,v)
        return B(0)*(p*(C(1+q)-C(1))+(w-p)*(C(q)-C(0)))
    return tuple((typ,g) for typ in types if (g:=calc(*typ)*scale//1))


def fees(keys,code,allowed,position,omit=()):
    assert set(omit)<=set(labels)
    rows={typ:[0]*864 for typ in types}
    for x in range(4,864,6):
        a,b,c,s,drop,large=position(1,x//2%16,x%27//3,0,code[14:])[:6]
        assert large and not s and not drop
        for (_,z,l,u,d,e,f,order),w in keys:
            if z!=1 or x%(1<<l)!=2*u:continue
            for typ,q in rates(a+8,b,c,d,e,f):
                rows[typ][x]+=w*q
    charges={}
    for n in labels:
        if n in omit:continue
        i,j,h,b,c=core.mixed[n]
        r=2**i*3**j
        k,g=gcd(r,864),gcd(r,144)
        assert k%g==0
        row=rows[h,b,c]
        subtotals=[sum(row[y::k]) for y in range(k)]
        charges[n]={y:Q(min(subtotals[y::g])*k,r*864*scale)
                    for y in range(g) if allowed(n,y,code,None,cut)}
    return charges


def gains(keys,code,prices,w,allowed,position,omit=()):
    assert sum(v for _,v in keys)==w
    charges=fees(keys,code,allowed,position,omit)
    delta=Counter()
    for n,row in charges.items():
        P={y:Q(prices[n][y],core.S) for y in row}
        old=max(P.values())
        new=max([Q()]+[P[y]-v for y,v in row.items()])
        assert old>=new
        delta[n]=(old-new)*10**15//w
    return tuple(delta[n] for n in labels)

cases=tuple(k for k in m.cases if k[0]+k[3]=='02')
code_for,request,price,t=m.code_for,m.request,m.price,m.t
position,cell=m.position,m.pair.cell


def source(tag):
    if tag=="0CL21011":return tag
    return m.m.source(tag[:4])+("H" if tag[7]=="1" and tag[4]!=tag[6] else tag[7])


def allowed(n,a,code,u,c):
    if n==462:return a%6==4
    if n==280:return a%4==0
    if n==336:return a%12!=4
    return m.allowed(n,a,code,u,c)


def install():
    m.pair.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert len(cases)==172 and len(data)==7 and set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def compare(tag,cert,bounds,domain=allowed):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    delta=[]
    def report(prices,w,g):
        assert w==total
        delta.extend(gains(keys,code,prices,w,domain,position))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(delta)==296
    return n,val,credit,sum(bool(v) for v in delta),sum(delta),val+credit+sum(delta)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit positive gains margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
