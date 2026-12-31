"""The small region for 378 and the quarter of 352."""
from pathlib import Path
from math import gcd
from collections import Counter
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from five378X import check as m
from end0BCDV import check as union
from end240DX.check import rates,labels
core,t,cut,six,Q=m.core,m.t,m.cut,m.six,m.Q
request,price,cell=union.request,union.price,union.cell
targets={'A':(352,378),'P':(378,),'Q':(352,)}


def trials(prefix):
    for h in '01':
        for y in '012':
            for e in '012':
                if prefix[1]!='C' and y+e not in ('00','10','01','11','12'):continue
                k=prefix+y+e+h
                for stage in 'PQ' if m.m.source(k)=='0DL2110' else 'A':
                    yield k+stage


cases=tuple(k for p in m.m.tags for k in trials(p))
assert len(cases)==len(set(cases))==194


def source(tag):
    return m.m.source(tag[:4])+tag[6:]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def position(z,t,j,k,params):
    return union.position(z,t,j,k,(*params[:4],*params[5:]))


def code_for(tag):
    assert tag in cases
    a=m.code_for(tag[:4]+'T')
    y,e,h=map(int,tag[4:7])
    return (*a[:14],y,9,e,h,tag[7],*a[16:])


def allowed(n,a,code,u,c):
    if n==396:return a%12==4+6*code[17]
    if n==378 and code[18]=='Q':return a%6==5
    if n==400:return a%2==0
    return m.allowed(n,a,(*code[:14],'T',9,*code[19:]),u,c)


def install():
    union.install()
    six.positions=position
    core.allowed=allowed


def fees(keys,code):
    charges=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,s,omit,large=position(1,i,j,0,code[14:])
                assert not omit and large and not s and b<=4 and c<=5
                for n,value in zip(labels,rates(a+8,b,c,d,e,f)):
                    slot=i%2 if n==660 else j%3 if n%9==0 else 0
                    charges[n,slot]+=w*value
    def cost(n,r):
        if (r-4)%gcd(6,n):return Q()
        if n%9==0:return min(charges[n,j] for j in range(3))
        return charges[n,r//2%2 if n==660 else 0]
    return {n:{r:cost(n,r)*Q(1,864) for r in range(gcd(n,144))
               if allowed(n,r,code,None,cut)} for n in labels}


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    charges=fees(keys,code)
    gains=[]
    delta=[]
    def report(prices,w,g):
        assert w==total
        for n in labels:
            original={r:Q(prices[n][r],core.S) for r in charges[n]}
            best=max(original.values())
            other=max([Q()]+[value-charges[n][r] for r,value in original.items()])
            assert best>=other
            gains.append((best-other)*10**15//w)
        for n,mod,r0 in ((352,8,2*int(tag[0])),(378,6,5)):
            if n not in targets[tag[-1]]:continue
            R=[r for r in range(gcd(n,144)) if allowed(n,r,code,None,cut)]
            best=max(prices[n][r] for r in R)
            other=max(prices[n][r] for r in R if r%mod!=r0)
            assert best>=other>=0
            delta.append((best-other)*10**15//(w*core.S))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(gains)==len(labels)
    return n,val,credit,*gains,*delta,val+credit+sum(gains)+min(delta)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit",*labels,"gains[352,378 by stage] margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
