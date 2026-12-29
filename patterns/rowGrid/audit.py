"""Different required rows, and incidence tests for both exchanges."""

from itertools import combinations,product

if not __debug__:
    raise RuntimeError("Enable assertions")


def accepts(counts,k):
    # Can the remaining cells be covered with k positions including
    # a pair on distinct rows? Try all ten choices for those rows.
    needed=sum(counts)
    return any(2+needed-(counts[i]>0)-(counts[j]>0)<=k
               for i,j in combinations(range(5),2))


def capacities():
    n=0
    for counts in product(range(8),repeat=5):
        h=sum(counts)
        for k in range(2,36):
            obstruction=h>k or (h==k and h==max(counts))
            assert accepts(counts,k)!=obstruction
            n+=1
    print("row vectors",8**5,"capacities",n)


def exchanges():
    row=column=single=0
    for r in range(2,5):
        # The first available row is G. The initial k occupied
        # columns can be placed first in the order of Y.
        for t in range(6):
            width=7-t
            for k in range(2,width+1):
                assert not accepts((k,0,0,0,0),k)
                for support in range(1<<width):
                    n=support.bit_count()
                    if not accepts((n,0,0,0,0),k):
                        assert n>=k
                    row+=1
                if not t:continue
                for support in product(range(2),repeat=5-r):
                    for lost in range(k):
                        counts=[0]*5
                        for c in range(k):
                            if c!=lost:counts[0]+=1
                        for i,b in enumerate(support):
                            counts[i]+=b
                        if not accepts(counts,k):
                            assert support[0] or sum(support)>=2
                            if r>=3:assert support[0]
                            single+=int(sum(support)==1)
                        column+=1
    print("row swaps",row,"column swaps",column,"unique row cases",single)


if __name__=="__main__":
    capacities()
    exchanges()
    print("PASS")
