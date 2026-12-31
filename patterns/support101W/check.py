"""Simultaneous one-coordinate restrictions with 270 by 30 in orientation 101."""
from pathlib import Path
from math import gcd
import gzip,json,sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from rightDistinctW import check as m
from gridDV.grid import live
from moreRightFV.support import minimal

core,cut,code_for,position=m.core,m.cut,m.code_for,m.position
cases=('L009','L029','L109','L309','L300','L302','L304')
# The first four comparisons leave 336 unmarked. The last three
# mark it and are used here only for the absence test at 352.
skip={10,22,28,30,40,42,60,66,70,88,100,112,126,150,198,210,250,270,330,378,462}
axes=(180,240,280,336,352,396,400,420,600)
L=10**15


def weights():
    with gzip.open(here/'weights.gz') as stream:data=json.load(stream)
    assert set(data)=={k[1:3] for k in cases}
    return {k:data[k[1:3]] for k in cases}


def allowed(n,a,code,u,c):
    if n==600:return True
    return m.allowed(n,a,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def compare(tag,cert,bounds):
    code=code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:m.prev.price(r) for r in {m.prev.request(k,code,cut) for k,v in keys}}
    results={}
    def report(prices,w,g):
        assert len(prices)==544 and w==sum(v for k,v in keys)
        for n,f in prices.items():
            if n in skip or (tag[-1]!='9' and n!=352):continue
            R={i:f[i] for i in range(gcd(n,144)) if allowed(n,i,code,None,cut)}
            M=max(R.values())
            assert min(R.values())>=0
            R[-1]=0
            results[n]={i:(g+m.Q(M-p,core.S))*L//w for i,p in R.items()}
    count,val=core.check(code,cut,None,cert,bounds,jobs,report=report)
    assert len(results)==(523 if tag[-1]=='9' else 1)
    return count,val,results


def projection(n,vals):
    g=gcd(144,n)
    P={x for x,v in vals.items() if x>=0 and v<=0}
    R=P&{x%g for x in live}
    assert R
    return R


def run(bounds):
    rows={}
    print('case tests base absence-352')
    for tag,cert in weights().items():
        count,val,row=compare(tag,cert,bounds)
        rows[tag]=row
        print(tag,count,val,row[352][-1],flush=True)
    broad=cases[:4]
    refined=cases[4:]
    assert all(rows[tag][352][-1]>0 for tag in refined)
    combined={}
    floors={}
    print('case label divisor residues')
    for tag in broad:
        for n,row in rows[tag].items():
            floor=row[-1]
            if tag=='L309' and n==352:
                floor=max(floor,min(rows[k][352][-1] for k in refined))
            floors[n]=min(floor,floors.get(n,floor))
            if floor<=0:continue
            R=projection(n,row)
            combined.setdefault(n,set()).update(R)
            if n in axes:
                d,r=minimal(R,gcd(144,n))
                print(tag,n,d,*r)
    assert len(floors)==523
    necessary={n for n,lower in floors.items() if lower>0}
    assert set(axes)<=necessary
    print('compulsory',len(necessary))
    print('label absence divisor residues')
    for n in sorted(necessary):
        d,r=minimal(combined[n],gcd(144,n))
        print(n,floors[n],d,*r)
    print('PASS')


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    run(bounds)
