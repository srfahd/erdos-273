"""Simultaneous placements under a small 240."""
from functools import cache
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from odd330X import check as m
from exterior60V import check as mark
from restore112DV import check as rect
Q,core,t,six,cut=m.Q,m.core,m.t,m.six,m.cut
price,request,factors=m.price,m.request,m.factors
first=tuple(tag[:4] for tag in m.cases if tag[-1]=='R')
cases=tuple(tag+'A' for tag in first)+tuple(tag+'B' for tag in first if tag[0]=='0' or tag[:2] in ('3B','3C'))


def code_for(tag):
    assert tag in cases
    base=m.code_for(tag[:4]+'R')
    return (*base[:14],tag[4],*base[15:])


def wanted(tag):
    if tag[-1]=='B':return (336,)
    return (198,378,462) if tag[:4]+'B' in cases else (198,378,462,336)


def allowed(n,a,code,u,c):
    if n==240:return a%2==1
    if n==330 or (code[14]=='B' and n in (198,378,462)):return a%6==4
    return m.allowed(n,a,code,u,c)


def position(z,t,j,k,params):
    return (*m.position(z,t,j,k,params),params[0])


@cache
def cell(z,caps,a,b,c,s,omit,large,stage):
    assert large
    if stage=='A':return mark.cell(z,caps,a,b,c,s,omit,True,'B',648)
    assert stage=='B'
    return rect.cell(z,caps,a,b,c,s,omit,True)


def install():
    m.install()
    six.positions=position
    six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k for k in cases if k[1] in 'BD'}
    for tag in cases:
        yield tag,data[tag.replace('C','B').replace('F','D')]


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    gains=[]
    def report(prices,w,g):
        assert w==total
        for n in wanted(tag):
            R=range(gcd(n,144))
            assert all(allowed(n,r,code,None,cut) and prices[n][r]>=0 for r in R)
            unit=12 if n==336 else 6
            best=max(prices[n][r] for r in R)
            other=max(prices[n][r] for r in R if r%unit!=4)
            gains.append((best-other)*10**15//(w*core.S))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(gains)==len(wanted(tag))
    return n,val,credit,*gains,val+credit+min(gains)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit gains[198,378,462 and/or 336] margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
