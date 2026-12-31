"""Locate both 198 and 396 under the four compulsory placements."""
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from fourOddDV import check as m
from end0BCDV.check import cell
core,price,request,cut,t,Q=m.core,m.price,m.request,m.cut,m.t,m.Q
ninths={'B':'013','C':'0124','D':'01','F':'01'}
cases=tuple(tag+s+j for tag in m.tags for s in "AB" for j in ninths[tag[1]])


def allowed(n,a,code,u,c):
    if n==198:return a%6 not in (4,5) if code[14]=='A' else a%6==5
    if n==396 and code[14]=='B':return a%6!=5
    if n in m.targets:return not m.violation(n,a)
    return m.allowed(n,a,code,u,c)


def position(z,t,j,k,params):
    a,b,c,s,omit,large=m.m.position(z,t,j,k,params[2:])
    if z:b+=int(j==params[1])
    assert b<=5 and c<=3
    return a,b,c,s,omit,large


def code_for(tag):
    assert tag in cases
    a=m.code_for(tag[:4])
    return (*a[:14],tag[4],int(tag[5]),*a[14:])


def install():
    m.install()
    m.six.positions=position
    m.six.cell=cell
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={m.source(tag[:5]) for tag in cases}
    for tag in cases:yield tag,data[m.source(tag[:5])]


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    total=sum(v for k,v in keys)
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    credit=saving*10**15//total
    assert n==len(keys) and credit>=0
    return n,val,credit,val+credit


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print("case tests base credit margin")
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
