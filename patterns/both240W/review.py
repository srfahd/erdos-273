"""Recompute the signed prices of the large tests using a literal integration."""
from pathlib import Path
from math import lcm
from collections import Counter
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import check as t
from group420 import bundle
from row270 import sieve as R
assert sys.argv[3:]==["--signed"]
t.core.tables(Path(sys.argv[1]))
t.install()
stats=Counter()
seen={}
prices=Counter()
for tag,cert in t.weights().items():
    code=t.code_for(tag)
    for k,v in cert:
        if k[0]!="p":continue
        assert type(v)==int and v>0
        _,z,l,u,d,e,f,perm=k
        if z>1:continue
        req=t.request(k,code,t.cut)
        _,depths,(shape,caps,order,bands)=req
        assert shape==((256>>l,)*81,5)
        assert tuple(perm)==order
        # Intersect the actual two support intervals of 70 in region 0.
        cols=range(u,8,2**(l-1))
        width=len(cols)
        keep=sum(z or i!=int(tag[1]) for i in cols)
        assert keep==width-(not z and int(tag[1]) in cols)
        endpoint=(2**(R.A-l))*keep//width
        stats[z,width]+=1
        if req in seen:
            prices.update(seen[req])
            continue
        row=Counter()
        coeff=lcm(*(x.denominator for line in bands for x in line))
        events=[]
        for a in range(l,R.A+1):
            lo=0 if a==R.A else 2**(R.A-a-1)
            hi=2**(R.A-a)
            for b in range(1,R.J+1):
                bottom=0 if b==R.J else 3**(R.J-b-1)
                top=3**(R.J-b)
                cut=top if z else max(bottom,min(top,8*3**(R.J-3)))
                active={m:tup[2:] for m,tup in t.core.mixed.items() if tup[0]<=a and tup[1]<=b}
                plain={m:tup for m,tup in active.items() if m!=70}
                area=max(0,min(hi,endpoint)-lo)*(cut-bottom)
                other=(hi-lo)*(top-bottom)-area
                if area:events.append((area*coeff,active))
                if other:events.append((other*coeff,plain))
                discount=bands[int(b==1)][min(a,4)-1]
                if discount:events.append((-(hi-lo)*(top-bottom)*int(coeff*discount),{m:v for m,v in active.items() if m%5}))
        assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*coeff
        if z:
            assert endpoint==2**(R.A-l)
            raw=bundle.experiment(caps,(70,210))(order,events)
        else:
            raw=R.experiment(caps,5,0)(order,events)
        got=t.price(req)
        assert set(got)==set(order) and len(order)==517
        for m in order:
            num=raw.get(m,0)
            val=(num+coeff-1)//coeff
            diff=got[m]-val
            assert 0<=diff<=(1-z),(tag,k[:7],m,val,got[m])
            row[z,diff]+=1
        prices.update(row)
        seen[req]=row
print(stats,prices,sum(prices.values()),len(seen))
print('PASS')
