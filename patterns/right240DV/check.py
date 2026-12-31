"""Exclude all eighths in R1 for 240 after the paired rows comparison."""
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
tags=tuple(
    h+tail for h in m.tags if h[0]=='0'
    for tail in (tuple(e+'999' for e in ('0234' if h[-1]=='0' else '0236'))+
                 tuple('1'+s+i+j for s,i in (('09','49') if h[-1]=='0' else ('00','02','04','06'))
                       for j in ('03' if h[1]=='B' else '0'))))
assert len(set(tags))==len(tags)==62


def allowed(n,a,code,u,c):
    e,s,i,j=code[14:18]
    if n in (198,396):return a%6==5
    if n==240:return a%6==4 and a%16==2*e
    if n==352:return a%8==0 if s==9 else a%16==2*s
    if n==400:return a%2==0
    if n==336 and i!=9:return a%6==4 and a%16==2*i
    if n in m.targets:return not m.violation(n,a)
    return m.allowed(n,a,code,u,c)


def position(z,t,j,k,params):
    e,s,i,u=params[:4]
    a,b,c,w,omit,large=m.m.position(z,t,j,k,params[4:])
    if z:
        if t%8==e and a<=440:a+=200
        b=min(5,b+(t%8==i)+(j==u))
    c+=int(s!=9 and t%16==s)
    return a,b,c,w,omit,large


def code_for(tag):
    assert tag in tags
    a=m.code_for(tag[:4])
    return (*a[:14],*map(int,tag[4:]),*a[14:])


def install():
    m.install()
    m.six.positions=position
    m.six.cell=cell
    core.allowed=allowed


def source(tag):
    return m.source(tag[:7])


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={source(tag) for tag in tags}
    for tag in tags:yield tag,data[source(tag)]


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
