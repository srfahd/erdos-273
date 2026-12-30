"""Check the congruence projections and all small block allocations in the proof."""
from collections import Counter
from itertools import combinations,combinations_with_replacement,product
from math import lcm,isqrt
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sixQuarters import check

S=(66,126,198,330,336,378,396,462)
M=(42,210,*S)
L=lcm(*M)
assert L==166320 and L%112==L%270==L%22==0


def projections():
    for m in M:
        assert m%6==0 and m in check.core.mixed
        assert all((m+1)%d for d in range(2,isqrt(m+1)+1))
    count=0
    for z in (3,5):
        for m in M:
            images={x%m for x in range(z,L,6)}
            assert images==set(range(z,m,6))
            for a in images:
                assert all(x%6==z for x in range(a,L,m))
        for a,b in product(range(7),range(11)):
            x,=[x for x in range(z,462,6) if x%7==a and x%11==b]
            assert all(y%42==x%42 and y%66==x%66 for y in range(x,L,462))
            count+=1
    print("period",L,"joint 42 and 66 projections",count)


def digits():
    # The excluded digit of 22, eight distinct digits of G, four private
    # digits of 42. The last four are chosen with possible repetitions.
    n=0
    for avoid in range(11):
        for free in combinations(set(range(11))-{avoid},8):
            left=set(range(11))-{avoid}-set(free)
            for original in product(left,repeat=4):
                first=original[0]
                second=next((x for x in original if x!=first),first)
                assert set(original)<={first,second}
                n+=1
    assert n==11*45*16
    # At most seven possible digits for the eight points in G.
    assert sum(Counter(p).most_common(1)[0][1]<2
               for p in combinations_with_replacement(range(7),8))==0
    print("digit assignments",n)


def flexible(large):
    # If 66 is available, a multiple of 66 can pass its block to it.
    if 66 not in large:
        for m in (198,396):
            if m in large:
                assert m%66==0
                large=(large-{m})|{66}
                break
    return {198,336,396}-large


def blocks():
    for size in (8,9,10):
        count=Counter()
        # First place one point in each nonempty block.
        for extra in combinations_with_replacement(S,size-8):
            big=set(extra)
            small=flexible(big)
            assert len(small)>=2
            n=len(S)-len(big)
            if 336 in small:
                assert small & {198,396}
                count["opposite"]+=1
            else:
                assert small=={198,396}
                assert n>=6
                for digits in combinations_with_replacement(range(3),n):
                    assert len(set(digits))<n
                count["thirds"]+=1
        print("size",size,"opposite halves",count["opposite"],"same third",count["thirds"])


if __name__=="__main__":
    projections()
    digits()
    blocks()
    print("PASS")
