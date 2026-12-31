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
if sys.argv[3:]==['--signed','--more']:
    import more as t
else:
    assert sys.argv[3:]==['--signed']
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
        _,(shape,caps,order,bands)=req
        assert shape==((256>>l,)*81,5)
        assert tuple(perm)==order
        # Surviving binary width in eighths of the large parity.
        cols=range(u,8,2**(l-1))
        width=len(cols)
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
            ix=min(hi,max(lo,width*2**(R.A-4)))
            for b in range(1,R.J+1):
                h=1 if b==R.J else 2*3**(R.J-b-1)
                active={m:tup[2:] for m,tup in t.core.mixed.items() if tup[0]<=a and tup[1]<=b}
                if ix>lo:events.append(((ix-lo)*h*coeff,active))
                assert ix==hi
                discount=bands[int(b==1)][min(a,4)-1]
                if discount:events.append((-(hi-lo)*h*int(coeff*discount),{m:v for m,v in active.items() if m%5}))
        assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*coeff
        if z:
            assert width==len(cols)
            raw=bundle.experiment(caps,(70,210))(order,events)
        else:
            # Directly integrate the two endpoint exponents, weighting
            # their actual event measures before rounding.
            revised=[]
            for n,vals in events:
                if n>0:
                    assert vals[70]==(1,1,0)
                    revised.append((3*n,vals))
                    revised.append((n,vals|{70:(2,1,0)}))
                else:
                    assert 70 not in vals
                    revised.append((4*n,vals))
            raw=R.experiment(caps,5,0)(order,revised)
            coeff*=4
        got=t.price(req)
        for m,num in raw.items():
            val=(num+coeff-1)//coeff
            diff=got[m]-val
            assert 0<=diff<=int(not z),(tag,k[:7],m,val,got[m])
            row[z,diff]+=1
        prices.update(row)
        seen[req]=row
print(stats,prices,sum(prices.values()),len(seen))
print('PASS')
