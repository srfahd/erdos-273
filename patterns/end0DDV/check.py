"""The two unions for 0D and 0F with 270 by 30."""
from pathlib import Path
from itertools import product
import sys
import gzip
import json
if not __debug__:raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from end0BCDV import check as m
core,t,cut=m.core,m.t,m.cut
install,allowed,cell,position=m.install,m.allowed,m.cell,m.position
price,request=m.price,m.request
cases=tuple('0'+d+'L9'+y+j+e+h for d in 'DF' for e,y in ('00','10','01','11','12')
            for j,h in product('012','01'))
assert len(set(cases))==60


def code_for(tag):
    assert tag in cases
    old=m.m0.code_for(tag[:4])
    return (*old[:14],*map(int,tag[4:]),*old[14:])


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={'0','1'}
    for tag in cases:yield tag,data[tag[-1]]


def compare(tag,cert,bounds):
    code=code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:price(r) for r in {request(k,code,cut) for k,v in tests}}
    n,val=core.check(code,cut,None,cert,bounds,jobs)
    weight=sum(v for _,v in tests)
    saving=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    credit=saving*10**15//weight
    assert n==len(tests) and credit>=0
    return n,val,credit,val+credit


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    print('case tests base credit margin')
    for tag,cert in weights():
        result=compare(tag,cert,bounds)
        print(tag,*result,flush=True)
        assert result[-1]>0
