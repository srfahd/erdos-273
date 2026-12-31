"""One simultaneous bound for eight pure classes and two full restorations."""
from functools import cache
from pathlib import Path
from math import gcd,lcm
from fractions import Fraction as Q
from itertools import product
import sys
import json
import gzip
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from outsideX import check as m
from restore112DV import check as r
core,cut,t,P,J=m.core,m.cut,m.t,r.P,r.J
position,cell,request,price,code_for=m.position,m.cell,m.request,m.price,m.code_for
source=m.source
shapes={"S":r.shapes["S"],"G":(3,((48,)*27+(16,)*27,5)),"F":(5,((47,)*54,5))}


def install():
    m.install()
    core.allowed=allowed
    return core.geometry


def restore(old,stage):
    r.shapes[stage]=shapes[stage]
    r.restore(old,stage)


@cache
def archive():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={s+k for k in m.cases if k[5]!="H" for s in shapes}
    return data


def weights(stage):
    for tag,prev in m.weights():
        if tag[-1]!="1":continue
        if stage=="S" and tag[5]=="H":
            yield tag,prev
        else:
            yield tag,archive()[stage+tag[:-1].replace("H","O")]


def allowed(n,a,code,v,c):
    if n==270:return a%6==5
    if n==336:return a%12==4
    return m.allowed(n,a,code,v,c)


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
        if stage!='S':return
        for d in J:
            p=prices[d]
            addresses=[x for x in range(144) if allowed(d,x,code,None,cut)]
            for z in (3,5):
                assert min(p[x] for x in addresses if x%6==z)*d>=W[z]*core.S
            non_small=max([p[x] for x in addresses if x%6 not in (3,5)]+[0])
            saving[d]=Q((max(p[x] for x in addresses)-non_small)*P,L*core.S)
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
    limit=-(b+extra)*P*w//(L*10**15)
    assert 0<=limit<24
    assert sum(v for k,v in tests if k[1:4]==[3,1,3])*54>=24*L
    possible=[]
    mandatory=set(J)
    for flags in product((False,True),repeat=len(J)):
        small={d for d,f in zip(J,flags) if f}
        loss=sum(saving[d] for d in J if d not in small)
        budget=Q(-(b+extra)*P*w,L*10**15)-loss
        if budget<0:continue
        mandatory.intersection_update(small)
        count=sum(P//d for d in small)-2*int(budget)
        possible.append((len(small),count))
    size=min(i for i,j in possible)
    private=min(j for i,j in possible)
    print('loss',limit,'small',size,'private',private,'required',*sorted(mandatory),flush=True)
    assert set(J[:4])<=mandatory and private>=372 and size>=5
    return private

if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    old=install()
    print("stage case tests base credit margin result")
    counts={}
    for stage in shapes:
        restore(old,stage)
        for tag,cert in weights(stage):counts[stage,tag]=run(stage,tag,cert,bounds)
    assert len(counts)==39
    results=[]
    for tag,cert in weights("S"):
        a,b,c=(counts[s,tag] for s in "GFS")
        assert a>=669 and b>=569 and a+b+c>=1621
        results.append((a,b,c,a+b+c))
        print("private",tag,*results[-1])
    print("minima",*map(min,zip(*results)))
    print("PASS")
