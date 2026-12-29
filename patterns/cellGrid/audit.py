"""Finite grid capacities and projected base supports."""

from itertools import combinations_with_replacement,product
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")


def capacities():
    # c[i] is the number of cells in residual row i. A pair may use
    # either of its cells on a position not needed for coverage.
    total=free=0
    for c in product(range(8),repeat=5):
        h=sum(c)
        pair_cost=min(2+sum(c[:i])+sum(c[i+1:])+max(0,c[i]-2) for i in range(5))
        # Build a canonical bit set on these rows. Each ordinary
        # slot consumes one remaining cell if there is any.
        pending=sum(((1<<n)-1)<<(7*i) for i,n in enumerate(c))
        for slots in range(36):
            assert bool(pending)==(h>=slots+1)
            pending&=pending-1
            free+=1
            if slots<2:continue
            feasible=pair_cost<=slots
            assert feasible==(h<slots or (h==slots and max(c)>=2))
            total+=1
    print("row vectors",8**5,"ordinary capacities",free,"pair capacities",total)


def swaps(height,width):
    # The residual cells have pairwise distinct positions. Their row
    # counts may be ordered since every exchange is tested.
    trials=0
    for size in range(1,height):  # Leave at least one singleton row.
        for across in range(1,width+1):
            for c in combinations_with_replacement(range(across+1),size):
                k=sum(c)
                if not k:continue
                for n in range(across+1):
                    # n is the occupancy on the tested singleton row.
                    alternatives=[sum(c[:i])+n+sum(c[i+1:]) for i in range(size)]
                    assert (min(alternatives)>=k)==(n>=max(c))
                    trials+=1
    print("swaps",height,width,trials)


def supports():
    # Use transformed residues with 28 on the even half of q=x/2.
    large={x for x in range(144) if x%6 in (0,4)}
    def trace(m,r):
        return {x for x in large if (x-r)%gcd(m,144)==0}
    assert trace(70,0)==large
    half=trace(28,0)
    assert half=={x for x in large if x//2%2==0}
    assert trace(140,2)==large-half
    count=1
    for m in (210,280,420):
        assert not trace(m,3)
        seen=set()
        for r in range(0,gcd(m,144),2):
            removed=trace(m,r)
            if not removed:continue
            if m==210:assert removed=={x for x in large if x%6==r}
            if m==280:assert removed=={x for x in large if x//2%4==r//2}
            if m==420:assert removed=={x for x in large if x%12==r}
            assert not seen&removed
            seen.update(removed)
            count+=1
        assert seen==large
    print("large addresses",len(large),"omission supports",count)


if __name__=="__main__":
    capacities()
    swaps(5,7)
    swaps(7,5)
    supports()
    print("PASS")
