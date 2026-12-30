"""Reprice 505 labels by congruence and check every extra mask by direct sums."""
from itertools import product
from math import gcd
from pathlib import Path
from functools import cache
import json
import sys
import numpy as np
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch420DV import export as prior
base,m,screen=prior.base,prior.m,prior.screen
axis='quarter280-eighth336/420/462'


@cache
def hits(n,z,l,u,domain):
    # The binary and ternary restrictions on an address are independent.
    assert z in (0,1,3,5) and (z<2 or l==1)
    x=2*u if z<2 else 1
    return tuple(i for i,v in enumerate(domain)
            if (v-z)%gcd(3,n)==0 and (v-x)%gcd(2**l,n)==0)


def costs(code,cert,pools):
    tests=[(k,v) for k,v in cert if k[0]=='p']
    total=sum(v for _,v in tests)
    assert total>0 and m.core.S==10**16
    gross={n:[0]*len(S) for n,S in pools.items()}
    for key,v in tests:
        table=m.price(m.request(key,code,m.cut))
        for n,S in pools.items():
            val=table[n]*v
            if val:
                for i in hits(n,*key[1:4],S):gross[n][i]+=val
    ans={}
    for n,row in gross.items():
        assert min(row)>=0
        top=max(row)
        ans[n]=[(top-u)//(1000*total) for u in row]
    return ans


def terms(tag,certs):
    old=m.code_for(tag)
    code=(*old[:14],(2,6,10,4),*old[14:])
    ns=set(m.core.mixed)-set(base.axes)
    assert len(ns)==505
    pools={n:tuple(v for v in range(gcd(n,144)) if base.allowed(n,v,code,None,m.cut)) for n in ns}
    costs3=[costs(code,c,pools) for c in certs]
    out=[]
    for n in ns:
        scores=set(zip(*(d[n] for d in costs3),strict=True))
        if (0,0,0) not in scores:out.append(scores)
    return out


def evaluate(tag,old,rows,choices):
    assert old==rows[:3]
    assert [r['source'] for r in old]==['placements','p','q']
    keys=old[0]['gain']
    scores=[]
    traces=[]
    left=None
    for test in old:
        # Expand with the first coordinate varying fastest.
        assert abs(test['base'])+sum(max(col.values()) for col in test['gain'].values())<2**46
        v=np.array([test['base']],dtype=np.int64)
        for k,vals in keys.items():
            prices=np.array([test['gain'][k][x] for x in vals],dtype=np.int64)
            v=(prices[:,None]+v[None,:]).ravel()
        assert len(v)==5927040
        if left is None:left=np.ones(len(v),dtype=bool)
        traces.append((v>0)&left)
        left&=v<=0
        scores.append(v)
    index=np.flatnonzero(left)
    survivors=len(index)
    gaps=np.array([v[index] for v in scores])
    remain=np.ones(len(index),dtype=bool)
    match=iter(rows[3:])
    totals=0
    points=sorted((w for w in product(range(7),repeat=3)
                   if 2<=sum(w)<=6 and gcd(*w)==1),key=sum)
    for w in points:
        x,y,z=w
        inc=sum(min(x*a+y*b+z*c for a,b,c in t) for t in choices)
        assert 0<=inc<2**48
        hits=(np.array(w,dtype=np.int64)@gaps+inc>0)&remain
        if not hits.any():continue
        row=next(match)
        assert row['source']==''.join(map(str,w))
        assert row['base']==sum(r['base']*c for r,c in zip(old,w))
        for k,vals in keys.items():
            for p in vals:
                d=sum(c*r['gain'][k][p] for r,c in zip(old,w))
                assert row['gain'][k][p]==d+(inc if k==axis else 0)
        mask=np.zeros(len(left),dtype=bool)
        mask[index[hits]]=True
        remain&=~hits
        traces.append(mask)
        totals+=int(hits.sum())
    assert next(match,None) is None
    free=np.zeros(len(left),dtype=bool)
    free[index[remain]]=True
    assert totals+int(free.sum())==survivors
    traces.append(free)
    tab=screen.matrix(rows)
    width=screen.split(tab)[1]
    for hit,expected in zip(traces,screen.bitsets(tab),strict=True):
        data8=np.packbits(hit.reshape(-1,width),axis=1,bitorder="little")
        assert expected==[int.from_bytes(v,'little') for v in data8]
    print(tag,len(choices),len(rows)-3,survivors,totals,int(free.sum()),flush=True)
    return totals


def run(path):
    assert sys.argv[3]=='--fast'
    bounds,original,extra=base.setup()
    m.six.positions=prior.position
    m.six.cell=prior.cell
    before=json.loads((prior.here/'cuts.json').read_text())
    after=json.loads(path.read_text())
    assert set(before)==set(after)==set(prior.first.tags)
    print("case conflict-labels extra-rows prior retired now")
    retired=0
    for tag in prior.first.tags:
        key=tag.replace('C','B')
        certs=original[tag],extra['p'][key],extra['q'][key]
        retired+=evaluate(tag,before[tag],after[tag],terms(tag,certs))
    print("additional exclusions",retired)
    print("PASS")
if __name__=='__main__':run(Path(sys.argv[4]) if len(sys.argv)>4 else here/'cuts.json')
