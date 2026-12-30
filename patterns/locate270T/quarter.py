"""Sharpness for the isolated first test, and the five residue classes for the lifts."""
from collections import Counter
from itertools import combinations, product
from math import ceil
if not __debug__:
    raise RuntimeError("Enable assertions")


def lower(m,l):
    return m+(l-1)*ceil(m/(6-l))


def check_counts():
    n=0
    best=100
    # Degree sequences of five lifts, sorted. Each holds at most seven points.
    from itertools import combinations_with_replacement
    for degree in combinations_with_replacement(range(8),5):
        for l in range(2,6):
            for m in range(1,8):
                if sum(degree[:6-l])>=m:
                    assert sum(degree)>=lower(m,l)
                    n+=1
    print("degree checks",n)
    n=0
    for l in range(2,6):
        for k in range(1,7):
            for xs in combinations_with_replacement(range(5),k):
                counts=Counter(xs)
                j=counts[4]
                rows=sum(lower(k+1-counts[i],l) for i in range(4))
                lifts=2*(k+1-j)
                assert rows+lifts>=4*l+5*k+2-j>=14
                best=min(best,rows+lifts)
                n+=1
    print("row allocations",n,"least bound",best)


def local():
    # A model for the low grid on a single fibre. No integer cover is asserted.
    V={(x+5*i,i) for x in range(5) for i in range(3)}
    labels={m:{v for v in V if v[0]%5==x} for x,m in enumerate((10,30,40,60))}
    labels[100]={v for v in V if v[0]==4}
    labels[150]={v for v in V if v[0]==9}
    labels[70]={v for v in V if v[0]%5==4 and v[1]==2}
    assert set.union(*labels.values())==V
    priv={m:len(s-set().union(*(t for j,t in labels.items() if j!=m))) for m,s in labels.items()}
    minima=[]
    for r in range(5):
        for rows in combinations(range(5),r):
            for lift in [None,*range(25)]:
                cells={(x%5,y) for x,y in V if x%5 not in rows and x!=lift}
                minima.append(len(cells))
    assert min(minima)==2
    assert sum(priv[m] for m in labels if m!=70)==14
    print("first test",len(minima),"minimum cells",min(minima))
    print("private counts",priv)


def reassignment():
    exposed = {x for x in range(1200) if x%4 and x%6 != 1 and x%12 != 2}
    capacity = [max(sum(x in exposed for x in range(a,1200,m)) for a in range(m))
                for m in (240,400,600,1200)]
    assert capacity == [5,2,2,1]
    print("capacity after 4 6 12",capacity)
    # A class not meeting E cannot improve the maximum coverage.
    for E, placement in [
            ({3,5,9,11}, {240:3,400:5,600:9,1200:11}),
            ({3,243,5,605,9}, {240:3,600:5,400:9})]:
        def trace(m,a):
            return {x for x in E if (x-a)%m==0}
        classes={m:trace(m,a) for m,a in placement.items()}
        assert E==set().union(*classes.values())
        bounds=[min(len(E-trace(d,a)-trace(400,b)) for a,b in product(E,repeat=2))
                for d in (240,600)]
        assert min(bounds)>=2
        private={m:len(s-set().union(*(t for j,t in classes.items() if j!=m)))
                 for m,s in classes.items()}
        assert all(n>=1 for n in private.values())
        if len(placement)<4:
            assert private[240]>=2 and private[600]>=2
        print("exposed",len(E),"minima",bounds,"private",private)



if __name__=="__main__":
    check_counts()
    local()
    reassignment()
