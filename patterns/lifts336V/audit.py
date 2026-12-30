"""Finite audit of the exchange with 336 and the auxiliary moduli."""
from itertools import product
from math import gcd,isqrt,lcm
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sixQuarters import check
if not __debug__:
    raise RuntimeError("Enable assertions")
AUX=(672,1008,2016)
PERIOD=lcm(112,126,336,*AUX)
assert PERIOD==2016 and lcm(112,6)==336
for m in (112,336,*AUX):
    assert all((m+1)%p for p in range(2,isqrt(m+1)+1))
    i,j,r,t,k=check.core.mixed[m]
    assert (r,t,k)==(0,1,0) and m==2**i*3**j*7


def lifts(a,m):
    return set(range(a%m,PERIOD,m))


def active(a,m):
    return {x for x in range(PERIOD//7) if (x-a)%(m//7)==0}


def check_trace(x):
    board=lifts(x,336)
    assert len(board)==6
    rows={y%672 for y in board}
    cols={y%1008 for y in board}
    assert len(rows)==2 and len(cols)==3
    assert {(y%672,y%1008) for y in board}==set(product(rows,cols))
    for y in range(x%42,126,42):
        col=board & lifts(y,126)
        assert len(col)==2 and len({z%1008 for z in col})==1
    for z in board:
        alt=next(iter(rows-{z%672}))
        for t in cols-{z%1008}:
            gap=board - lifts(alt,672) - lifts(t,1008)
            assert len(gap)==2 and z in gap
            point,=gap-{z}
            assert lifts(alt,672)|lifts(t,1008)|lifts(point,2016)==board-{z}


def check_swap(r):
    R0=lifts(8-r,6)
    R1=lifts(r,6)
    R6=lifts(1,6)
    tests=0
    for a in range(1,112,2):
        X=lifts(a,112)
        x,={y%336 for y in X&R1}
        check_trace(x)
        assert X&R1==lifts(x,336)
        y,={z%336 for z in X&R0}
        assert X&R0==lifts(y,336) and active(y,336)==active(a,112)&R0
        for b in range(r,336,6):
            if a%4!=b%4 or a==b%112:continue
            Y=lifts(b,336)
            assert X.isdisjoint(Y)
            retain=lifts(b,112)|lifts(y,336)
            assert (X|Y) - retain - R6==X&R1
            tests+=1
    return tests


def check_promotion(d):
    assert d%336==0
    for a in range(d):
        assert lifts(a,d)<=lifts(a,336)
        assert active(a,d)<=active(a,336)
        assert len(lifts(a,d))==PERIOD//d


def masks():
    S=set(product(range(2),range(3)))
    fams=[[{(i,j)for j in range(3)} for i in range(2)],
          [{(i,j)for i in range(2)} for j in range(3)], [{s} for s in S]]
    for m in product([0,1],repeat=3):
        covers=[set().union(*h) for h in product(*(a for a,r in zip(fams,m) if r))]
        boards=[{s for s,j in zip(S,K)if j} for K in product([0,1],repeat=6)]
        surv=[h for h in boards if not any(h<=b for b in covers)]
        if m in ((1,1,0),(1,0,1)):
            assert surv==[h for h in boards if all(len(h&r)>=2 for r in fams[0])]
        print(''.join(map(str,m)),min(map(len,surv)),len(surv))


if __name__=="__main__":
    print('swap cases',sum(check_swap(r) for r in (3,5)))
    for d in AUX:
        check_promotion(d)
    print('promotion cases',sum(AUX))
    masks()
    print('PASS')
