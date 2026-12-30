"""Available additions and simultaneous losses of witnessing quarters."""
from itertools import combinations, product
from math import gcd,isqrt,lcm
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sixQuarters import check


def supports():
    parts = {
        (1,1):(280,420,600),
        (2,1):(112,240,336,400,1200),
        (4,1):(672,3360),
        (8,1):(448,),
        (1,3):(180,630,2520),
        (1,9):(270,378,540,756,7560),
        (1,27):(810,1620,2268),
    }
    total=0
    for (binary,ternary),labels in parts.items():
        for m in labels:
            assert all((m+1)%p for p in range(2,isqrt(m+1)+1))
            i,j,r,t,k=check.core.mixed[m]
            f=5**r*7**t*11**k
            assert m==2**i*3**j*f
            assert binary==2**max(i-3,0) and ternary==3**max(j-1,0)
            if m in (240,400,600,1200):assert f in (5,25)
            if m not in (400,600,1200):assert f in (5,7,35)
            total+=1
    print("available moduli",total)


def trace(m,period,old):
    # The whole old progression with period 'period' lies in one residue
    # modulo m iff period is divisible by m.
    assert period%m==0
    return old%m


def placements():
    count=0
    for z in (3,5):
        for x in range(z,150,6):
            for q in (1,3,5,7):
                base,=[i for i in range(x,600,150) if i%8==q]
                assert trace(600,lcm(8,150),base)==base
                for m,n in combinations((240,400,1200),2):
                    for y in range(base,6000,600):
                        target=trace(m,1200,base) if y%1200==base else trace(n,1200,base+600)
                        assert y%(m if y%1200==base else n)==target
                    count+=1
        for x in range(8-z,210,6):
            for q in (1,3,5,7):
                base,=[i for i in range(x,840,210) if i%8==q]
                assert trace(420,lcm(4,210),base)%210==x
                for m in (280,420):
                    assert trace(m,lcm(8,210),base)%35==x%35
                    count+=1
    assert {240,400,600,1200}.isdisjoint((280,420))
    print("quarter placements",count)


def alternatives():
    n=0
    for a,b in product(range(2,5),repeat=2):
        if max(a,b)!=4:continue
        for flags in product(range(2),repeat=6):
            stock={x for x,v in zip((240,400,600,1200,280,420),flags) if v}
            x=600 not in stock or len(stock & {240,400,1200})<2
            y=280 not in stock or 420 not in stock
            if max(a-int(x),b-int(y))<4 or a+b-x-y<6:
                continue
            assert a==4 and not x or b==4 and not y
            assert not x or b==4 and not y
            assert not y or a==4 and not x
            if a+b==6:assert not x and not y
            if 420 not in stock:
                # A half removes two quarters of B. An additional 280
                # can remove a further quarter of the other half.
                if a+b-2-int(280 not in stock)<6:continue
                assert a==b==4 and 280 in stock
            n+=1
    print("admitted inventories by sizes",n)


if __name__=="__main__":
    supports()
    placements()
    alternatives()
    print("PASS")
