"""Replay the normalized positions, address restrictions and physical charges."""
from itertools import permutations,product
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from all296DV import audit as previous,intervals


def placements():
    seen=set()
    for prefix in check.m.m.m.tags:
        if prefix[0] not in '01' or prefix[3]!='0':continue
        c={'B':0,'C':1}.get(prefix[1])
        orbit=set()
        for a in permutations(range(3)):
            if a[0]!=0 or (c is not None and a[c]!=c):continue
            for b in product(permutations(range(3)),repeat=3):
                if c is not None and b[c][0]:continue
                p=tuple(a[j%3]+3*b[j%3][j//3] for j in range(9))
                for tag in check.cases:
                    if tag[:4]!=prefix:continue
                    y,u,e,h=map(int,tag[4:])
                    orbit.add((p[y]%3,p[u],p[e]%3,h))
                    seen.add(tag)
        assert orbit==set(product(range(3),range(9),range(3),range(2)))
        previous.stats['placements']+=len(orbit)
    assert seen==set(check.cases)


if __name__=="__main__":
    # The address and price checks in the preceding comparison are independent
    # of the specific tags and use exactly the same allowed() and position().
    assert check.allowed is check.m.allowed and check.position is check.m.position
    previous.placements=placements
    previous.check.weights=check.weights
    previous.check.here=check.here
    previous.run()
