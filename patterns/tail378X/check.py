"""The 30 remaining positions with 378 in the small grid."""
from pathlib import Path
from math import gcd
from collections import Counter
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from pair378X import check as m
from pair378X.audit import retained
from end240DX.check import rates,labels
core,t,cut,six,Q=m.core,m.t,m.cut,m.six,m.Q
request,price,cell=m.request,m.price,m.cell


def split(k):
    if k[0]=='3' or k[4:]=='000':return '9'
    return '0246' if k[3]=='2' else '024'


cases=tuple(k+s+i for k in sorted(retained()) for s in ('04' if k[0]+k[3]=='00' else k[0])
            for i in split(k))
assert len(cases)==len(set(cases))==122


def source(tag):
    return m.m.m.source(tag[:4])+tag[6:]


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(k) for k in cases}
    for k in cases:yield k,data[source(k)]


def position(z,t,j,k,params):
    a,b,c,s,omit,large=m.position(z,t,j,k,(*params[:5],*params[7:]))
    u,i=params[5:7]
    c+=int(t==u)
    if z:
        b+=int(t%8==i)
    assert b<=5 and c<=6
    return a,b,c,s,omit,large


def code_for(tag):
    assert tag in cases
    a=m.code_for(tag[:7]+('Q' if tag[:7] in ('0DL2110','0FL2110') else 'A'))
    return (*a[:19],*map(int,tag[7:9]),*a[19:])


def allowed(n,a,code,u,c):
    if n==352:return a%16==2*code[19]
    if n==378:return a%6==5
    if n==336 and code[20]!=9:return a%6==4 and a%16==2*code[20]
    return m.allowed(n,a,(*code[:19],*code[21:]),u,c)


def install():
    m.install()
    six.positions=position
    core.allowed=allowed


def fees(keys,code):
    charges=Counter()
    for (_,z,l,u,d,e,f,order),w in keys:
        if z!=1:continue
        for i in range(u,16,2**(l-1)):
            for j in range(9):
                a,b,c,s,omit,large=position(1,i,j,0,code[14:])
                assert not omit and large and not s and b<=5 and c<=6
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
