"""Two ternary unions and a quarter split at 352 with 270 by 42."""
from collections import Counter
from pathlib import Path
from math import gcd
import gzip,json,sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from end0BCDV import check as m
from gain112DV.check import rates
from zone240X import check as zone
core,Q,t,cut=m.core,m.Q,m.t,m.cut
price,request,cell=m.price,m.request,m.cell
labels=490,660,990,1050,1470
assert [core.mixed[n] for n in labels]==[
    (1,0,1,2,0),(2,1,1,0,1),(1,2,1,0,1),(1,1,2,1,0),(1,1,1,2,0)]


def branch(tag):
    y,u,e,h=map(int,tag[4:8])
    if tag[0]=="3" and h:
        if y!=e:return "A"
        if u%3==0:return "IN"
    return "U"


raw=tuple(q+x[1:3]+i+x[4:] for q,i in ("00","02","10","30") for x in m.cases)
cases=tuple(tag+s for tag in raw for s in branch(tag))
assert len(set(raw))==448 and len(set(cases))==len(cases)==455


def code_for(tag):
    assert tag in cases
    old=m.m0.code_for(tag[:4])
    return (*old[:14],*map(int,tag[4:8]),tag[-1],*old[14:])


def position(z,t,j,k,params):
    y,u,e,h,s=params[:5]
    a,b,c,v,omit,large=m.position(z,t,j,k,(y,u,e,h,*params[5:]))
    if s=="I" and t==3:c+=1
    assert b<=5 and c<=6 and large and not v
    return a,b,c,v,omit,large


def allowed(n,a,code,u,c):
    if n==240:return a%6==5
    if n==400:return a%2==0
    if n==396:return a%12==4+6*code[17]
    if n==352:
        if code[18]=="I":return a%16==6
        if code[18]=="N":return a%8!=6
    return zone.allowed(n,a,(*code[:14],"B",*code[19:]),u,c)


def install():
    m.install()
    m.m.six.positions=position
    core.allowed=allowed


def name(tag):
    return tag[-1] if tag[-1]!="U" else tag[0]+tag[3]+tag[7]


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={name(tag) for tag in cases}
    for tag in cases:yield tag,data[name(tag)]


def reductions(keys,code):
    fees=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,*_=position(1,i,j,0,code[14:])
                _,(x,y,p,r,_)=rates(a+8,b,c,d,e,f)
                fees[490,0]+=w*x
                fees[660,i%2]+=w*y
                fees[990,j%3]+=w*y
                fees[1050,0]+=w*p
                fees[1470,0]+=w*r
    def cost(n,r):
        if (r-4)%gcd(6,n):return Q()
        if n==990:return min(fees[n,j] for j in range(3))
        return fees[n,(r//2)%2 if n==660 else 0]
    return {n:{r:cost(n,r)*Q(1,864) for r in range(gcd(n,144))
               if allowed(n,r,code,None,cut)} for n in labels}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for _,v in keys)
    credit=sum(w*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),w in keys)
    gains=[]
    def report(prices,w,g):
        assert total==w
        if tag[-1]=="U":
            gains.extend([0]*len(labels))
            return
        fees=reductions(keys,code)
        for n in labels:
            old={r:Q(prices[n][r],core.S) for r in fees[n]}
            gain=max(old.values())-max([Q()]+[old[r]-cost for r,cost in fees[n].items()])
            assert gain>=0
            gains.append(gain*10**15//w)
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert n==len(keys) and credit>=0 and len(gains)==len(labels)
    add=credit*10**15//total
    return n,val,add,*gains,val+add+sum(gains)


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
