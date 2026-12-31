"""Locate three labels simultaneously or separately on the small-240 branch."""
from pathlib import Path
from math import gcd
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small240X import check as m
Q,core,t,six,cut=m.Q,m.core,m.t,m.six,m.cut
price,request,factors=m.price,m.request,m.factors
position,cell=m.position,m.cell
targets={240:(6,5),396:(6,4),400:(2,0)}
subsets={'T':tuple(targets),'P':(240,400),'H':(240,),'J':(396,),'K':(400,)}
groups={'0BL0':'T','0BL2':'T','1BL0':'T','1DL0':'T',
        '0DL0':'HJK','0DL2':'PJ','3BL0':'PJ','3DL0':'HJK'}


def canonical(tag):
    return tag[0]+tag[1].replace('C','B').replace('F','D')+tag[2:]


cases=tuple(tag+s for tag in m.first for s in groups[canonical(tag)])
for tag in m.first:
    assert sorted(n for s in groups[canonical(tag)] for n in subsets[s])==sorted(targets)


def code_for(tag):
    assert tag in cases
    base=m.m.code_for(tag[:4]+'R')
    return (*base[:14],'B',*base[15:])


def allowed(n,a,code,u,c):
    if n==336:return a%12==4
    return m.allowed(n,a,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)==set(map(canonical,cases))
    for tag in cases:
        yield tag,data[canonical(tag)]


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    gains=[]
    def report(prices,w,g):
        assert w==total
        for n in subsets[tag[-1]]:
            unit,residue=targets[n]
            R=[r for r in range(gcd(n,144)) if allowed(n,r,code,None,cut)]
            assert all(prices[n][r]>=0 for r in R)
            best=max(prices[n][r] for r in R)
            other=max(prices[n][r] for r in R if r%unit!=residue)
            gains.append((best-other)*10**15//(w*core.S))
    n,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0 and len(gains)==len(subsets[tag[-1]])
    return n,val,credit,*gains,val+credit+min(gains)


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit gains[240,396,400 restricted to subset] margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
