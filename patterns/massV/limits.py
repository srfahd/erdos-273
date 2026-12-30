"""Read the integer bounds. Derive counts for all prefixes and all nine-sets."""
from collections import Counter
import gzip
from heapq import heappush, heappop
from itertools import combinations
from pathlib import Path
import sys
if __package__:
    from . import check
else:
    import check

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent


def read(mode):
    with gzip.open(here/(mode+".gz"),"rt") as f:
        assert next(f).split()==["geometry","case","tests","base",*map(str,check.free)]
        data={}
        for line in f:
            cut,tag,n,b,*p=line.split()
            gain=dict(zip(check.free,map(int,p),strict=True))
            assert int(n)>0 and int(b)<=0 and min(gain.values())>=0
            assert (cut,tag) not in data
            data[cut,tag]=(int(n),int(b),gain)
    assert list(data)==[(c,t) for c in check.t.cuts for t in check.t.tags]
    return data


def prefix(b,gains):
    # Retain the cheapest affordable absences seen so far.
    heap=[]
    for i,cost in enumerate(gains,1):
        heappush(heap,-cost)
        b+=cost
        if b>0:b+=heappop(heap)
        assert b<=0
        yield i-len(heap)


def residual(data):
    for (cut,tag),(n,b,f) in data.items():
        small=sorted(f[m] for m in check.special)
        if b+sum(small[:9])>0:continue
        for group in combinations(check.special,9):
            if b+sum(f[m] for m in group)<=0:yield cut,tag,group


def main():
    answer=[]
    for mode in ("fast","signed"):
        data=read(mode)
        print(mode,len(data),"tests",sum(n for n,_,_ in data.values()))
        minima=[len(check.free)]*len(check.free)
        counts=Counter()
        for n,b,f in data.values():
            limits=list(prefix(b,f.values()))
            minima=[min(x,y) for x,y in zip(minima,limits,strict=True)]
            # Verify selected cuts by summing the largest affordable number
            # of missing labels in ascending order of charge.
            for d in (240,420,600,1000,2500,10000,30000,10**6):
                prices=sorted(x for m,x in f.items() if m<=d)
                r=len(prices)-limits[len(prices)-1]
                assert b+sum(prices[:r])<=0<b+sum(prices[:r+1])
            counts[list(prefix(b,[f[m] for m in check.special]))[-1]]+=1
        left=list(residual(data))
        assert len(left)==13 and len({(c,t) for c,t,_ in left})==6
        print("17 moduli before refinement",sorted(counts.items()))
        print("nine-sets left",len(left))
        answer.append((minima,left))
    assert answer[0]==answer[1]
    minima,left=answer[0]
    print("last modulus, prefix size, guaranteed present")
    for i,(m,count) in enumerate(zip(check.free,minima,strict=True),1):
        print(m,i,count)
    for c,t,g in left:print("residual",c,t,*g)
    print("PASS")


if __name__=="__main__":
    main()
