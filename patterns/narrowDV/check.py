"""Restore one column or one row in the ordinary small-region tests."""
from functools import cache
from math import gcd,lcm
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch420DV import export as prior
base,m=prior.base,prior.m
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
tags=prior.first.tags
shapes={'N':(3,((35,)*27+(4,)*27,5)),
        'R':(5,((47,)*42,5)),
        'C':(5,((48,)*41,5))}
P=256*243


def allowed(n,r,code,u,c):
    if not base.allowed(n,r,code,u,c):return False
    if n in (198,462):return r%6==4
    return True


@cache
def cell(z,caps,a,b,c,s,omit,large):
    if not z:return m.cell(z,caps,a,b,c,s,omit,large)
    assert not omit and not s and not large and b<=4 and c<=4 and a<=640
    return prior.mark.cell(z,caps,a,b,c,s,omit,0,(0,None),shorten=False,rectangle=True)


def install():
    m.install()
    six.cell=cell
    core.allowed=allowed
    return core.geometry


def restore(old,stage):
    region,shape=shapes[stage]
    ordinary,fees=old(region,1,0,cut)
    initial=((35,)*27+(3,)*27,5) if region==3 else ((47,)*41,5)
    assert ordinary==initial and len(fees)==27
    def prices(cols):
        return {n:core.up(Q(sum(min(i,256//gcd(256,n))
                                for i in cols[:243//gcd(243,n)]),lcm(n,P))) for n in fees}
    assert prices(initial[0])==fees
    new=prices(shape[0])
    if stage=='N':assert new==fees
    @cache
    def geometry(z,l,u,c):
        if (z,l,u)!=(region,1,0):return old(z,l,u,c)
        assert c==cut
        return shape,new
    core.geometry=geometry


def weights(stage):
    name={'N':'weights','R':'rows','C':'wide'}[stage]
    with gzip.open(here/(name+'.gz')) as stream:data=json.load(stream)
    assert set(data)=={k.replace('C','B') for k in tags}
    for tag in tags:yield tag,data[tag.replace('C','B')]


def run(stage,tag,cert,bounds):
    region,shape=shapes[stage]
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    reqs={m.request(k,code,cut) for k,v in tests}
    for k,v in tests:
        if k[1]==region and k[3]==0:
            assert k[2]==1 and m.request(k,code,cut)[2][2][0]==shape
    jobs={r:m.price(r) for r in reqs}
    n,b=core.check(code,cut,None,cert,bounds,jobs)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    w=sum(v for _,v in tests)
    z=sum(v for k,v in tests if k[1]==region and k[3]==0)
    extra=credit*10**15//w
    assert n==len(tests) and extra>=0 and z>0
    units=Q((b+extra)*P*w,z*10**15)
    required=-(-units.numerator//units.denominator)
    print(stage,tag,n,b,extra,b+extra,required,flush=True)
    return required


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    old=install()
    print('stage case tests base credit margin required')
    minima=[]
    for stage in shapes:
        restore(old,stage)
        minima.append(min(run(stage,tag,cert,bounds) for tag,cert in weights(stage)))
    print('minima',*minima)
    assert min(minima)>0
