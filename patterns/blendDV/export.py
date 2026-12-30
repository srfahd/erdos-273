"""Correlate three regional inequalities on the remaining 532 labels."""
from pathlib import Path
from itertools import product
from math import gcd
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from batch420DV import export as prior
base,m,screen=prior.base,prior.m,prior.screen
axis="quarter280-eighth336/420/462"
weights=[t for s in range(2,7) for t in product(range(s+1),repeat=3)
         if sum(t)==s and gcd(*t)==1]


def adjustments(local,inputs,bounds,old):
    vectors=[]
    def record(prices,w):
        gains={}
        for n,f in prices.items():
            if n in base.axes:continue
            pool=[f[r] for r in range(gcd(n,144)) if base.allowed(n,r,local,None,m.cut)]
            maximum=max(pool)
            assert min(pool)>=0
            gains[n]=[(maximum-x)*base.scale//(w*m.core.S) for x in pool]
        assert len(gains)==532
        vectors.append(gains)
    q,i,r,h=local[14]
    addresses=[h] if h==4 else [0,5]
    for row,cert in zip(old,inputs,strict=True):
        data=base.row(local,row["source"],cert,bounds,False,record)
        v=data["gain"]
        assert all(v[n]==row["gain"][n] for n in v if n not in ("280","336","420","462"))
        for a in addresses:
            check=data["base"]+sum(v[str(n)][str(d)] for n,d in zip((280,336,420,462),(2*q,2*i,r,a)))
            assert check==row["base"]+row["gain"][axis][f"{q}{i}/{r}/{a}"]
    terms=[list(zip(*(v[n] for v in vectors),strict=True)) for n in vectors[0]]
    terms=[t for t in terms if (0,0,0) not in t]
    for x,y,z in weights:
        inc=sum(min(x*a+y*b+z*c for a,b,c in t) for t in terms)
        for a in addresses:yield (x,y,z),f"{q}{i}/{r}/{a}",inc


def combine(rows,wt,bonus):
    def total(xs):return sum(x*y for x,y in zip(xs,wt,strict=True))
    gain={a:{b:total(r["gain"][a][b] for r in rows) for b in vals}
          for a,vals in rows[0]["gain"].items()}
    assert set(gain[axis])==set(bonus)
    for k in gain[axis]:gain[axis][k]+=bonus[k]
    return dict(source="".join(map(str,wt)),base=total(r["base"] for r in rows),gain=gain)


def process(tag):
    bounds,original,other=base.setup()
    code=m.code_for(tag)
    m.six.positions=prior.position
    m.six.cell=prior.cell
    key=tag.replace("C","B")
    old=json.loads((prior.here/"cuts.json").read_text())[tag]
    inputs=original[tag],other["p"][key],other["q"][key]
    assert [r["source"] for r in old]==["placements","p","q"]
    bonuses={wt:{} for wt in weights}
    for q,i,r,h in product((0,2),range(0,8,2),(0,4,10),(0,4)):
        if i==code[-4]:continue
        local=(*code[:14],(q,i,r,h),*code[14:])
        for wt,k,v in adjustments(local,inputs,bounds,old):
            bonuses[wt][k]=v
    rows=old+[combine(old,wt,bonuses[wt]) for wt in weights]
    masks=list(screen.bitsets(screen.matrix(rows)))
    kept=rows[:3]+[row for row,mask in zip(rows[3:],masks[3:-1],strict=True) if any(mask)]
    exact=screen.matrix(kept)
    assert list(screen.bitsets(exact))==list(screen.bitsets(list(screen.narrow(exact))))
    assert list(screen.bitsets(exact))[-1]==masks[-1]
    print(tag,len(rows),len(kept),sum(x.bit_count() for x in masks[-1]),file=sys.stderr,flush=True)
    return tag,kept


if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    from multiprocessing import get_context
    assert len(sys.argv) in (4,5) and sys.argv[3]=="--fast"
    workers=int(sys.argv[4]) if len(sys.argv)>4 else 6
    assert 1<=workers<=12
    with ProcessPoolExecutor(workers,mp_context=get_context("spawn")) as pool:
        out=dict(pool.map(process,prior.first.tags))
    print(json.dumps(out,indent=1))
