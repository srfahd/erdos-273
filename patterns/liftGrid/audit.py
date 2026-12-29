"""Finite swaps on the 25 by 7 grid."""

from functools import cache

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def lift(x,i):
    return 127<<(7*(x+5*i))


@cache
def row(x):
    return sum(lift(x,i) for i in range(5))


@cache
def cell(x,y):
    return sum(1<<(7*(x+5*i)+y) for i in range(5))


def join(pairs):
    mask=0
    for p in pairs:mask|=cell(*p)
    return mask


def check():
    # Rename G to 0, the singleton to 1, any other g to 2,
    # and the k cell columns to the first k positions.
    counts=[0,0]
    for k in range(2,8):
        cells=[(0,j) for j in range(k)]
        for g in (0,2):
            # The old lift of g may be normalized to index zero.
            L=lift(g,0)
            old=L|row(1)|join(cells)
            for i in range(5):
                new=lift(1,i)|row(0)
                for mask in range(128):
                    if mask.bit_count()>=k:continue
                    choices=[(1,j) for j in range(7) if mask>>j&1]
                    fixed=row(1)&~(lift(1,i)|join(choices))
                    for y in (range(-1,7) if g else (-1,)):
                        pair=choices+([(g,y)] if y>=0 else [])
                        other=fixed
                        if g:other|=L&~(cell(g,y) if y>=0 else 0)
                        if not pair:pair=[(0,0),(1,0)]
                        if len({x for x,c in pair})<2:pair.append((0,0))
                        assert len(pair)<=k and len({x for x,c in pair})>=2
                        assert not old&~(new|other|join(pair))
                        counts[0]+=1
        L=lift(2,0)
        old=L|join(cells)
        for j in range(k):
            for i in range(5):
                for y in range(7):
                    fixed=(L&~cell(2,y))|(cell(0,j)&~lift(0,i))
                    pair=[p for p in cells if p!=(0,j)]+[(2,y)]
                    assert len(pair)==k and len({x for x,c in pair})==2
                    assert not old&~(fixed|lift(0,i)|join(pair))
                    counts[1]+=1
    print("singleton and cell exchanges",*counts)
    print("PASS")


if __name__=="__main__":
    check()
