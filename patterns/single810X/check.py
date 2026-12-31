"""Exclude the digit of 100 at 810 by combining the placements of 400 and 336."""
from pathlib import Path
from math import gcd
from fractions import Fraction as Q
import sys
import gzip
import json
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batchDKX import export as m
core,cut,t,source=m.core,m.cut,m.t,m.source
price,request,cell,factors=m.price,m.request,m.cell,m.factors
parents=(m.here/'support.txt').read_text().splitlines()[1].split()[1:]
assert len(parents)==14 and set(parents)<=set(m.parents())
cases=tuple(tag+s for tag in parents for s in ('81357' if tag.startswith('3XL017') else '9'))


def code_for(tag):
    assert tag in cases
    code=m.code_for(tag[:7])
    return (*code[:24],int(tag[7]),*code[24:])


def position(z,t,j,k,params):
    a,b,c,omit=m.position(z,t,j,k,(*params[:10],*params[11:]))
    if z and t%8==params[10]:a+=40
    return a,b,c,omit


def allowed(n,a,code,v,c):
    if n==400:
        if code[24]==8:return a%4==0
        if code[24]!=9:return a%16==2*code[24]
    if n==540 and a%12 not in (0,11):return False
    if n in (1008,2592) and a%6 not in (3,5):return False
    if n in (990,2310) and a%6!=4:return False
    return m.allowed(n,a,code,v,c)


def install():
    m.install()
    m.m.dg.prev.prev.prev.m.six.positions=position
    core.allowed=allowed


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    with gzip.open(m.here/'weights.gz') as stream:old=json.load(stream)
    assert len(data)==15 and set(data)=={k for k in cases if k[-1]!='9'}
    for tag in cases:yield tag,data[tag] if tag in data else old[tag[:7]]


def due(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    pay=Q(0)
    for (_,z,l,u,d,e,f,order),v in keys:
        if z!=1:continue
        for i in range(u,8,2**(l-1)):
            q=1+(i%2==0)+(i==int(tag[3]))+(i==int(tag[6]))
            factor=min(1,Q((7-q)*1000,7*(1000-e)))
            n=24-5*(i%2)-4*(i in (1,3,5) and i==code[24])
            pay+=v*Q(1000*n,(1000-d)*162000)*factor
    result=[]
    def report(prices,w,gap):
        assert w==sum(v for k,v in keys)
        maxprice=max(prices[810][r] for r in range(gcd(810,144)) if allowed(810,r,code,None,cut))
        value=gap+credit+Q(maxprice,core.S)
        left=value*10**15//w
        expense=-((-pay)*10**15//w)
        result.extend([len(keys),left,expense,left-expense])
    core.check(code,cut,None,cert,bounds,jobs,report=report)
    return result


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print('case tests deletion exceptions margin')
    for tag,cert in weights():
        result=due(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
