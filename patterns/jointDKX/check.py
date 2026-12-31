"""Distinct private cells at eight pure labels, 1008 and 270."""
from fractions import Fraction as Q
from itertools import product
from math import gcd,lcm,ceil
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batchDKX import export as m
core,cut=m.core,m.cut
P=256*243
J=(432,576,1152,1296,2592,3456,3888,10368)
assert all(P%n==0 and gcd(n,144)==144 for n in J)
assert gcd(P,1008)==144 and gcd(P,270)==54 and P//lcm(144,54)==144
assert core.mixed[1008]==(4,2,0,1,0) and core.mixed[270]==(1,3,1,0,0)


def weights():
    rows=(m.here/'support.txt').read_text().splitlines()
    tags=rows[1].split()[1:]
    assert len(tags)==len(set(tags))==14 and rows[-1]=='PASS'
    supports={}
    for line in rows[3:-1]:
        n,d,*r=map(int,line.split())
        supports[n]={x%6 for x in range(48) if x%d in r}
    assert all(supports[n]=={3,5} for n in (*J[:5],1008))
    with gzip.open(m.here/'weights.gz') as stream:data=json.load(stream)
    for tag in tags:yield tag,data[tag]


def fixed():
    rows=(m.here.parent/'restoreX'/'signed.txt').read_text().splitlines()
    counts=[int(w[2])+int(w[3]) for line in rows if (w:=line.split())[0]=='private']
    assert len(counts)==13 and min(counts)==1240
    return min(counts)


def rates(tests):
    W={z:sum(v for k,v in tests if k[1]==z) for z in (3,5)}
    L=min(W.values())
    assert L>0
    u={3:Q(),5:Q()}
    b=delta=Q()
    weighted=0
    for (_,z,l,t,d,e,f,order),v in tests:
        if z not in W:continue
        assert l==1 and (t==0 or (z,t)==(3,3))
        if t==3:weighted+=v
        x=Q(1000,7*(1000-e))
        y=Q(1000,5*(1000-d))
        assert 0<x<=1 and 0<y<=1
        u[z]+=v*x
        if z==5:
            b+=v*y
            delta+=v*x*y
    a=max(u.values())
    assert 0<2*delta<a<b and 2*(a+b)<L
    assert 27*weighted>=12*L
    return W,L,a,b,delta


def evaluate(tag,cert,bounds):
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:m.price(r) for r in {m.request(k,code,cut) for k,v in tests}}
    assert all(not ({270,1008}&set(r[1])) for r in jobs)
    W,L,a,b,delta=rates(tests)
    credit=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in tests)
    results=[]
    def report(prices,w,g):
        q=(g+credit)*P
        assert 0<=-q<12*L
        M={}
        save={}
        for n in (*J,270,1008):
            f=prices[n]
            R=[x for x in range(gcd(n,144)) if m.allowed(n,x,code,None,cut)]
            assert min(f[x] for x in R)>=0
            unit=Q(P,core.S)
            M[n]=max(f[x] for x in R)*unit
            if n not in J:continue
            for z in W:
                assert min(f[x] for x in R if x%6==z)*n>=core.S*W[z]
            save[n]=M[n]-max([0]+[f[x] for x in R if x%6 not in (3,5)])*unit
            assert save[n]>=0
        for flags in product((False,True),repeat=3):
            missing={n for n,out in zip(J[5:],flags) if out}
            z=q+sum(save[n] for n in missing)
            if z>0:continue
            loss=(-z)//L
            total=sum(P//n for n in J if n not in missing)
            alone=ceil((z+M[1008])/a)
            second=ceil((z+M[270])/b)
            first=total+alone
            joint=total+ceil((z+M[1008]+M[270]-423*(b-a)-144*(a-delta))/a)
            results.append((8-len(missing),total-2*loss,alone,second,first,joint))
    count,_=core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert count==len(tests) and results
    return (count,*map(min,zip(*results)))


def run(bounds):
    print("case tests small-J private-J private-1008 private-270 J-and-1008 distinct")
    rows=[]
    for tag,cert in weights():
        vals=evaluate(tag,cert,bounds)
        print(tag,*vals,flush=True)
        rows.append(vals)
    minima=tuple(map(min,zip(*(r[1:] for r in rows))))
    print("tests",sum(r[0] for r in rows),"minima",*minima)
    assert minima==(6,396,333,347,751,1037)
    print("reserved",fixed(),"total",fixed()+minima[-1])
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:] in (["--signed"],["--fast"])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    run(bounds)
