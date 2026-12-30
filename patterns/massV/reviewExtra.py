"""Independent check of the six alternative full-order certificates."""
from pathlib import Path
from itertools import combinations
from math import gcd
from collections import Counter
import gzip, json, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from even210 import audit as previous
from row270.sieve import task as direct

core=check.core
special=tuple(sorted(check.special))


def cases(mode):
    with gzip.open(check.here/(mode+".gz"),"rt") as f:
        labels=list(map(int,next(f).split()[4:]))
        result=Counter()
        for row in f:
            cut,tag,n,base,*prices=row.split()
            gain={m:int(prices[labels.index(m)]) for m in special}
            if int(base)+sum(sorted(gain.values())[:9])<=0:
                for subset in combinations(special,9):
                    if int(base)+sum(gain[m] for m in subset)<=0:
                        result[cut,tag]+=1
    return result


def verify(bounds):
    cases9=cases("signed")
    assert cases9==cases("fast") and len(cases9)==6 and sum(cases9.values())==13
    with gzip.open(check.here/"weights.gz") as f:
        orders,weights=json.load(f)
    assert set(weights)=={c+"-"+t for c,t in cases9}
    for name in weights:
        for key,w in weights[name]:
            if key[0]=="p":key[-1]=orders[key[-1]]
            if key[0]!="eq":assert w>0
    expected=(check.here/"extra-signed.txt").read_text().splitlines()[1:-2]
    allsets=costs=0
    print("cut tag old-exceptions tests base smallest-sum direct-check repriced-margin")
    for cut,tag in sorted(cases9):
        cert=weights[cut+"-"+tag]
        code=check.t.prev.code_for(tag)
        assert core.allowed is check.t.allowed
        for m in check.free:
            g=gcd(m,144)
            assert {r for r in range(g) if core.allowed(m,r,code,None,cut)}==(
                {0,4} if m in (150,210) else set(range(g)))
        jobs={}
        prices={m:Counter() for m in special}
        W=0
        for k,w in cert:
            if k[0]!="p":continue
            _,z,l,u,d,e,f,order=k
            previous.compare(z,l,u,(d,e,f),tag)
            req=check.request(k,code,cut)
            assert tuple(order)==req[2] and set(order)==set(core.mixed)
            assert not (set(core.geometry(z,l,u,cut)[1]) & set(prices))
            row=core.task(req)
            if not jobs:assert row==direct(req)
            jobs[req]=row
            grid=[x for x in range(144) if x%3+3*(x%2)==z and (x//2-u)%2**(l-1)==0]
            for m,tab in prices.items():
                for x in {x%gcd(m,144) for x in grid}:tab[x]+=w*row[m]
            W+=w
        n,base=core.check(code,cut,None,cert,bounds,jobs)
        fees={m:max(tab.values())*10**15//(W*core.S) for m,tab in prices.items()}
        totals=[(sum(fees[m] for m in group),group) for group in combinations(special,9)]
        smallest,worst=min(totals)
        assert base+smallest>0
        assert expected.pop(0).split()==list(map(str,(cut,tag,n,base,smallest,base+smallest)))
        allsets+=len(totals)
        second={}
        for req,row in jobs.items():
            shape,caps,order,bands=req
            perm=tuple(m for m in order if m not in worst)+worst
            actual=core.task((shape,caps,perm,bands))
            second[req]=actual|dict.fromkeys(worst,0)
            for m in set(row)-set(worst):
                assert actual[m]<=row[m]
                costs+=1
        _,margin=core.check(code,cut,None,cert,bounds,second)
        assert margin>=base+smallest
        print(cut,tag,cases9[cut,tag],n,base,smallest,base+smallest,margin,flush=True)
    assert not expected
    print("subsets",allsets,"survivor price checks",costs)
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    n,u=map(Path,sys.argv[1:3])
    core.tables(n)
    verify(core.revised(n,u))
