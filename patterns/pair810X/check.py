"""The digit at 810 and the two classes at 126 and 378."""
from pathlib import Path
from math import gcd
from fractions import Fraction as Q
import sys
import gzip
import json
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from outer810X import check as m
core,cut,t,source=m.core,m.cut,m.t,m.source
price,request,cell,factors,position,allowed=m.price,m.request,m.cell,m.factors,m.position,m.allowed
install=m.install
cases=tuple(tag+s for tag in m.m.cases for s in ('0246' if tag in ('3XL017','0XL219') else '9'))


def code_for(tag):
    assert tag in cases
    code=m.m.code_for(tag[:6])
    return (*code[:22],int(tag[-1]),*code[22:])


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    old=dict(m.m.weights())
    assert set(data)==set(cases)-{'0XL0199','3XL0099'}
    for tag in cases:yield tag,data[tag] if tag in data else old[tag[:6]]


def due(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
    def cost(kind):
        pay=Q(0)
        for (_,z,l,u,d,e,f,order),v in keys:
            if z!=1:continue
            for i in range(u,8,2**(l-1)):
                if kind=='D' and i%4==1:continue
                q=1+(i%2==0)+(i==int(tag[3]))+(i==int(tag[-1]))
                count=q+{'D':0,'C':2,'F':1}[kind]
                assert count<=6
                factor=min(1,Q((7-count)*1000,7*(1000-e)))
                width=Q(24-5*(i%2),25) if kind=='F' else 1
                pay+=v*Q(1000,(1000-d)*8*810)*factor*width
        return pay
    result=[]
    def report(prices,w,gap):
        assert w==sum(v for k,v in keys)
        maxprice=max(prices[810][r] for r in range(gcd(810,144)) if allowed(810,r,code,None,cut))
        value=gap+credit+Q(maxprice,core.S)
        result.extend([len(keys),value*10**15//w]+[(value-cost(k))*10**15//w for k in 'DCF'])
    core.check(code,cut,None,cert,bounds,jobs,report=report)
    return result


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print('case tests deletion digit-40 two-more one-more-F')
    for tag,cert in weights():
        result=due(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert min(result[2:])>0
