"""Check the distinct ternary positions at 126 and 378."""
from itertools import product,permutations
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from meet198DV import audit as previous
stats=previous.stats


def placements():
    seen=set()
    for prefix in check.m.m.tags:
        if prefix[:4] not in {k[:4] for k in check.cases}:continue
        c={"B":0,"C":1}.get(prefix[1])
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
        assert orbit=={(y,j,e,h) for y,j,e,h in product(range(3),range(9),range(3),range(2)) if y==e and j%3}
        stats['placements']+=len(orbit)
    assert seen==set(check.cases)

if __name__=="__main__":
    previous.check=check
    previous.placements=placements
    previous.run()
