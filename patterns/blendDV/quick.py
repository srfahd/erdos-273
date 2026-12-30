"""Correlate the three inequalities using every mixed price address."""
from pathlib import Path
from itertools import product
from math import gcd
from collections import Counter
import json
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from blendDV.export import prior,combine,axis
base,m,screen=prior.base,prior.m,prior.screen


def prices(code,cert):
    labels=sorted(set(m.core.mixed)-set(base.axes))
    assert len(labels)==505
    vectors={n:Counter() for n in labels}
    w=0
    for k,v in cert:
        if k[0]!="p":continue
        w+=v
        _,z,l,u=k[:4]
        req=m.request(k,code,m.cut)
        f=m.price(req)
        for n in labels:
            if not f[n]:continue
            for r in m.core.residues(z,l,u,gcd(n,144)):
                vectors[n][r]+=v*f[n]
    gains={}
    for n,f in vectors.items():
        pool={r:f[r] for r in range(gcd(n,144)) if base.allowed(n,r,code,None,m.cut)}
        maximum=max(pool.values())
        assert min(pool.values())>=0
        gains[n]=[(maximum-x)*base.scale//(w*m.core.S) for x in pool.values()]
    return gains


def process(tag):
    _,original,other=base.setup()
    code=m.code_for(tag)
    m.six.positions=prior.position
    m.six.cell=prior.cell
    code=(*code[:14],(0,4,0,0),*code[14:])
    key=tag.replace("C","B")
    old=json.loads((prior.here/"cuts.json").read_text())[tag]
    inputs=original[tag],other["p"][key],other["q"][key]
    assert [r["source"] for r in old]==["placements","p","q"]
    vectors=[prices(code,c) for c in inputs]
    terms=[list(zip(*(v[n] for v in vectors),strict=True)) for n in vectors[0]]
    terms=[t for t in terms if (0,0,0) not in t]
    rows=list(old)
    for s in range(2,7):
        for x,y,z in product(range(s+1),repeat=3):
            if x+y+z!=s or gcd(x,y,z)!=1:continue
            inc=sum(min(x*a+y*b+z*c for a,b,c in t) for t in terms)
            if inc>0:rows.append(combine(old,(x,y,z),dict.fromkeys(old[0]["gain"][axis],inc)))
    exact=screen.matrix(rows)
    masks=list(screen.bitsets(exact))
    kept=rows[:3]+[row for row,mask in zip(rows[3:],masks[3:-1],strict=True) if any(mask)]
    assert list(screen.bitsets(screen.matrix(kept)))[-1]==masks[-1]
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
