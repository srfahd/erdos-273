"""Recover compulsory unmarked labels and their projected supports from both lists."""
from collections import defaultdict
from math import gcd,isqrt
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import export as e
else:
    import export as e
from moreRightFV.support import minimal


def recover(tag,cert,bounds,row):
    code=e.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=='p']
    jobs={r:e.price(r) for r in {e.request(k,code,e.cut) for k,v in tests}}
    credit=sum(v*e.t.envelope(z,l,u,(d,f,p),code)[3]
               for (_,z,l,u,d,f,p,order),v in tests)
    cuts={}
    def report(prices,w,g):
        assert len(prices)==544 and w==sum(v for k,v in tests)
        base=(g+credit)*e.L//w
        assert base==row['base']
        for n,f in prices.items():
            d=gcd(n,48)
            maxima={}
            for r in range(gcd(n,144)):
                if not e.allowed(n,r,code,None,e.cut):continue
                assert f[r]>=0
                maxima[r%d]=max(maxima.get(r%d,0),f[r])
            M=max(maxima.values())
            gain={i:(M-v)*e.L//(e.core.S*w) for i,v in maxima.items()}
            if n in e.axes:
                assert gain=={int(i):v for i,v in row['gain'][str(n)].items()}
            if n not in e.m.skip:
                gain[-1]=M*e.L//(e.core.S*w)
                cuts[n]={i:base+v for i,v in gain.items()}
    e.core.check(code,e.cut,None,cert,bounds,jobs,report=report)
    assert len(cuts)==516
    return cuts


def run(bounds):
    old=dict(e.m.weights())
    snapshot=json.loads((e.here/'cuts.json').read_text())
    with gzip.open(e.here/'weights.gz') as stream:new=json.load(stream)
    assert len(new)==26 and set(new)<=set(e.parents())==set(snapshot)
    union=defaultdict(set)
    losses={}
    count=0
    kept=[]
    for tag in e.parents():
        lists=[old[e.parent(tag)]]
        if tag in new:lists.append(new[tag])
        rows=snapshot[tag]
        assert len(rows)==len(lists)
        cuts=[recover(tag,cert,bounds,row) for cert,row in zip(lists,rows)]
        count+=len(cuts)
        if max(row['base'] for row in rows)>0:continue
        kept.append(tag)
        for n in cuts[0]:
            assert all(c[n].keys()==cuts[0][n].keys() for c in cuts)
            value={x:max(c[n][x] for c in cuts) for x in cuts[0][n]}
            margin=value.pop(-1)
            losses[n]=min(losses.get(n,margin),margin)
            possible={x for x,v in value.items() if v<=0}
            assert possible
            union[n].update(possible)
    assert count==62 and len(kept)==14
    required={n for n in losses if losses[n]>0}
    assert set(e.support)<=required and len(required)==65
    print('comparisons',count,'unmarked',len(losses),'compulsory',len(required))
    print('remaining',*kept)
    print('m divisor allowed residues')
    for n in sorted(required):
        assert all((n+1)%k for k in range(2,isqrt(n+1)+1))
        g=gcd(n,48)
        B=union[n]&{x%g for x in e.live}
        assert B
        d,R=minimal(B,g)
        print(n,d,*R)
    print('PASS')


if __name__=='__main__':
    assert sys.argv[3:] in (['--signed'],['--fast'])
    note,update=map(Path,sys.argv[1:3])
    e.core.tables(note)
    bounds=e.core.revised(note,update)
    e.install()
    run(bounds)
