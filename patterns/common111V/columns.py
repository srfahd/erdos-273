"""Finite audit of the insertion bound on rows and columns."""
from itertools import combinations, combinations_with_replacement
if not __debug__:
    raise RuntimeError("Enable assertions")
bounds=[[] for a in range(18)]
for k in range(2,5):
    for a in range(18):
        c=1+a//(k-1)
        cap=a+1+c
        # The maximal term may be omitted. Clipping every coordinate
        # to a+1 preserves all lower bounds on the remaining sum.
        opts=combinations_with_replacement(range(1,a+2),k)
        minimum=min(sum(x) for x in opts if sum(x[:-1])>a)
        assert max(k,cap)==minimum
        bound=max(6*k+1, k+4*cap+2+a)
        assert bound>=13+6*a
        uniform=max(6*k+1, k+4*cap+2+a+(k>=3))
        bounds[a].append(52+2*(k==4)+21*a+uniform)
        # q1 is absent if G is the digit of 40.
        for quarters in combinations(range(4),k):
            for common40 in (True,False):
                if common40 and 1 in quarters:continue
                both=int(0 in quarters and 2 in quarters)
                total=52+21*a+2*(not common40)+max(6*k+1,k+4*cap+2+a+both)
                assert total>=bounds[a][-1]
    print('quarters',k,'absence counts',18)
print('absent k2 k3 k4 uniform')
for a,row in enumerate(bounds):
    uniform=max(70,min(row))
    assert uniform>=max(70,65+27*a)
    print(a,*row,uniform)
print('PASS')
