"""Reintegrate the changed binary rank and compare all incremental prices."""
from pathlib import Path
from collections import Counter
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from even420V import check as t
from group420 import bundle
from row270 import sieve as R
from all270 import signed
assert sys.argv[3:]==["--signed"]
t.core.tables(Path(sys.argv[1]))
t.install()
stats=Counter()
prices=Counter()
seen={}
mixed=t.core.mixed
assert mixed[420]==(2,1,1,1,0) and mixed[280]==(3,0,1,1,0)
for tag,cert in t.weights():
    code=t.code_for(tag)
    for k,v in cert:
        if k[0]!="p":continue
        req=t.request(k,code,t.cut)
        z,depths,(shape,caps,order,bands)=req
        stats[z]+=1
        assert depths in ((),(1,))
        if req in seen:
            prices.update(seen[req])
            continue
        row=Counter()
        old=t.price(req)
        original=mixed[420]
        try:
            mixed[420]=(3,1,1,1,0)
            new=t.price.__wrapped__(req)
        finally:
            mixed[420]=original
        events=[]
        for (a,b),(n,_) in signed.histogram(shape,R.A,R.J).items():
            assert a>=1 and b>=1
            if a!=2 or not n:continue
            active={m:tup[2:] for m,tup in mixed.items() if tup[0]<=a and tup[1]<=b}
            if not depths:
                assert not z and order[-1]==70
                del active[70]
            removed=dict(active)
            assert removed.pop(420)==(1,1,0)
            # Rank-zero discounts affect neither event difference as they
            # evaluate exactly the sublist with modulus prime to five.
            events.extend(((n,active),(-n,removed)))
        if not events:
            assert old==new
            row[z,0]=len(old)
        else:
            compute=bundle.experiment(caps,(70,210)) if z==1 else R.experiment(caps,5,0)
            delta=compute(order,events)
            for m in old:
                d=delta[m]-old[m]+new[m]
                assert d in (0,1),(tag,k[:7],m,delta[m],old[m],new[m])
                row[z,d]+=1
        prices.update(row)
        seen[req]=row
print("tests",sorted(stats.items()),"requests",len(seen))
print("differences",sorted(prices.items()),"prices",sum(prices.values()))
print('PASS')
