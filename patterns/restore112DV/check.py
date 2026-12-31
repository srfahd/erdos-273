"""Restore two binary and two ternary reservations in separate tests."""
from functools import cache
from itertools import product
from math import gcd,lcm
from pathlib import Path
import gzip
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from small280V import check as m
from markRightFV import check as mark
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
tags=tuple(q+k+'L9' for q in '013' for k in 'BCDF')
shapes={'S':(3,((35,)*27+(3,)*27,5)),
        'W':(3,((47,)*27+(15,)*27,5)),
        'M':(5,((47,)*53,5))}
P=256*243
J=(432,576,1152,1296,2592,3456,3888,10368)
assert all(P%d==0 and gcd(144,d)==144 for d in J)


def allowed(n,r,code,u,c):
    if n in (240,280):return r%2==0
    if n==420:return r%12 in (0,4,10)
    if n==336:return r%12==4
    if n in (198,462,330,378):return r%6==4
    return m.allowed(n,r,code,u,c)


@cache
def cell(z,caps,a,b,c,s,omit,large):
    if not z:return m.cell(z,caps,a,b,c,s,omit,large)
    assert not omit and not s and large and b<=4 and c<=4 and a<=640
    return mark.cell(z,caps,a+8,b,c,s,omit,0,(0,None),shorten=False,rectangle=True)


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
    if stage=='S':assert new==fees
    @cache
    def geometry(z,l,u,c):
        if (z,l,u)!=(region,1,0):return old(z,l,u,c)
        assert c==cut
        return shape,new
    core.geometry=geometry


@cache
def archive():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={s+t+k for s in 'WM' for t in '03' for k in ('','B')}|{'S'+tag[:2].replace('C','B') for tag in tags}
    return data


def weights(stage):
    for tag in tags:
        if stage=='S':
            yield tag,archive()['S'+tag[:2].replace('C','B')]
        elif tag[0]!='1':
            yield tag,archive()[stage+tag[0]+('B' if tag[1] in 'BC' else '')]


def run(stage,tag,cert,bounds):
    region,shape=shapes[stage]
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    reqs={m.request(k,code,cut) for k,v in tests}
    for k,v in tests:
        if k[1]==region and k[3]==0:
            assert k[2]==1 and m.request(k,code,cut)[2][2][0]==shape
    jobs={r:m.price(r) for r in reqs}
    W={z:sum(v for k,v in tests if k[1]==z) for z in (3,5)}
    L=min(W.values())
    assert L>0
    saving={}
    def report(prices,total,gap):
        if stage!='S' or tag[0]=='1':return
        for d in J:
            assert all(allowed(d,r,code,None,cut) for r in range(144))
            p=prices[d]
            # Every address in each small region pays its entire pure fee.
            for z in (3,5):
                assert min(p[r] for r in range(z,144,6))*d>=W[z]*core.S
            non_small=max(p[r] for r in range(144) if r%6 not in (3,5))
            saving[d]=Q((max(p.values())-non_small)*P,L*core.S)
            assert all(v>=0 for v in p.values()) and saving[d]>=0
    n,b=core.check(code,cut,None,cert,bounds,jobs,report=report)
    credit=sum(v*t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    w=sum(v for _,v in tests)
    z=sum(v for k,v in tests if k[1]==region and k[3]==0)
    extra=credit*10**15//w
    assert n==len(tests) and extra>=0 and z>0
    print(stage,tag,n,b,extra,b+extra,end=' ')
    if stage!='S':
        cells=-(-(b+extra)*P*w//(z*10**15))
        print(cells,flush=True)
        return cells
    if tag[0]=='1':
        assert b+extra>0 and not saving
        print('excluded',flush=True)
        return
    limit=-(b+extra)*P*w//(L*10**15)
    assert 0<=limit<=25
    possible=[]
    mandatory=set(J)
    for flags in product((False,True),repeat=len(J)):
        small={d for d,f in zip(J,flags) if f}
        loss=sum(saving[d] for d in J if d not in small)
        # Compare with the unfloored budget first.
        budget=Q(-(b+extra)*P*w,L*10**15)-loss
        if budget<0:continue
        mandatory.intersection_update(small)
        count=sum(P//d for d in small)-2*int(budget)
        possible.append((len(small),count))
    size=min(i for i,j in possible)
    private=min(j for i,j in possible)
    assert {432,576,1152}<=mandatory and size>=5
    print('loss',limit,'small',size,'private',private,'required',*sorted(mandatory),flush=True)
    return private


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    old=install()
    print('stage case tests base credit margin result')
    counts={}
    for stage in shapes:
        restore(old,stage)
        for tag,cert in weights(stage):counts[stage,tag]=run(stage,tag,cert,bounds)
    assert len(counts)==28
    rows=[]
    for tag in tags:
        if tag[0]=='1':continue
        a,b,c=(counts[s,tag] for s in 'WMS')
        assert a>540 and b>423
        rows.append((a,b,c,a+b+c))
        print('private',tag,*rows[-1])
    print('minima',*map(min,zip(*rows)))
    print('PASS')
