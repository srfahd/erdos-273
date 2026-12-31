"""Literal integration of the prices with a changed support or union."""
from pathlib import Path
from math import lcm
from collections import Counter
import sys
if not __debug__:raise RuntimeError("Enable assertions")
import check as t
from unionR1L import direct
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
        if not ((z==0 and tag[-1]=='N') or (z==1 and tag[-1]=='W')):continue
        req=t.request(k,code,t.cut)
        how,(_,((shape,caps,order,bands),flag,delta),union)=req
        assert shape==((256>>l,)*81,5) and not flag and not delta
        assert tuple(perm)==order
        cols=range(u,8,2**(l-1))
        width=sum(i%2==1 or z==1 for i in cols)
        stats[z,width]+=1
        if req in seen:
            prices.update(seen[req])
            continue
        row=Counter()
        got=t.price(req)
        if z:
            literal=direct.direct((req[1][1][0],flag,delta,union))
            for n,p in literal.items():
                diff=got[n]-p
                assert 0<=diff<=3
                row[z,diff]+=1
            prices.update(row)
            seen[req]=row
            continue
        coeff=lcm(*(x.denominator for line in bands for x in line))
        events=[]
        for a in range(l,R.A+1):
            lo=0 if a==R.A else 2**(R.A-a-1)
            hi=2**(R.A-a)
            ix=min(hi,max(lo,width*2**(R.A-4)))
            for b in range(1,R.J+1):
                h=1 if b==R.J else 2*3**(R.J-b-1)
                active={m:tup[2:] for m,tup in t.core.mixed.items() if tup[0]<=a and tup[1]<=b}
                plain={m:tup for m,tup in active.items() if m!=70}
                if ix>lo:events.append(((ix-lo)*h*coeff,active))
                if ix<hi:events.append(((hi-ix)*h*coeff,plain))
                discount=bands[int(b==1)][min(a,4)-1]
                if discount:
                    events.append((-(hi-lo)*h*int(coeff*discount),{m:v for m,v in active.items() if m%5}))
        assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*coeff
        raw=R.experiment(caps,5,0)(order,events)
        for n,num in raw.items():
            val=(num+coeff-1)//coeff
            diff=got[n]-val
            assert diff==0,(tag,k[:7],n,val,got[n])
            row[z,diff]+=1
        prices.update(row)
        seen[req]=row
print(stats,prices,sum(prices.values()),len(seen))
print('PASS')
