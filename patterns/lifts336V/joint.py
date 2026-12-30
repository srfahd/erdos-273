"""Arithmetic checks for the entire-trace exchange and the two finer grids."""
from itertools import product
from math import isqrt, lcm
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sixQuarters import check


def transfers():
    six=(126,198,330,378,396,462)
    assert lcm(336,*six)==166320
    for m in (*six,448,2688):
        assert all((m+1)%p for p in range(2,isqrt(m+1)+1))
        assert m in check.core.mixed
    for m in six:
        assert m%6==0 and 166320%m==0
    count=0
    for r in (3,5):
        old=set(range(8-r,336,6))
        region=set(range(r,336,6))
        frame=set(range(1,336,6))
        for a,b in product(range(1,112,2),region):
            X=set(range(a,336,112))
            Y=set(range(b%112,336,112))
            assert Y&region=={b}
            y,=X&old
            assert X-region-frame=={y}
            assert y%16==a%16 and y%3==(8-r)%3
            count+=1
    print("arbitrary traces",count,"joint period",lcm(336,*six))


def extensions():
    for bins in ((672,448),(672,448,2688)):
        period=lcm(336,1008,2016,*bins)
        assert period==336*3*2**len(bins)
        for i,m in enumerate(bins,1):
            assert lcm(336,m)==336*2**i
            assert check.core.mixed[m][2:]==(0,1,0)
        count=0
        for r in (3,5):
            for x in range(r,336,6):
                grid=set(range(x,period,336))
                for hole in grid:
                    chosen=[(m,hole+(336<<i)) for i,m in enumerate(bins)]
                    # The other two columns on the surviving binary address.
                    chosen.extend([(1008,hole+336),(2016,hole+2*336)])
                    selected={t for t in grid if any((t-y)%m==0 for m,y in chosen)}
                    assert selected==grid-{hole}
                    count+=1
        print("period",period,"cells",period//336,"omissions",count)


if __name__=="__main__":
    transfers()
    extensions()
    print("PASS")
