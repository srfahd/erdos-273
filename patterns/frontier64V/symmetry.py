"""Check the action on the binary tree and on the 64 address tuples."""
from collections import Counter
from itertools import product
from pathlib import Path
if not __debug__:
    raise RuntimeError("Enable assertions")


def flip(x, depth):
    """Truncate the action on the normalized binary component at given depth."""
    assert 0 <= x < (1 << depth)
    return x ^ 4 if depth >= 3 and x % 4 == 0 else x


def quarter(q):
    return flip(2*q, 3)//2


def check_binary():
    # Finite consistency checks through the depth of 256.
    for depth in range(9):
        for x in range(1 << depth):
            y=flip(x, depth)
            assert flip(y, depth)==x
            if depth <= 2 or x%4:
                assert x==y
            for d in range(depth+1):
                assert y%(1<<d)==flip(x%(1<<d),d)
            if depth>=3 and x%2==0:
                assert y//2%4==quarter(x//2%4)
    assert [quarter(q) for q in range(4)]==[2,1,0,3]
    for mask, target in [('012','012'), ('013','123'), ('0123','0123')]:
        assert sorted(quarter(int(q)) for q in mask)==list(map(int,target))


def audit(path):
    head,*records=path.read_text().splitlines()
    axes=(112,180,198,240,250,270,280,330,336,378,396,420,462,600)
    assert head.split()==['domain','index',*map(str,axes)]
    lookup={}
    ids=set()
    for line in records:
        tag,rank,*digits=line.split()
        assert len(digits)==len(axes)
        assert (tag,*digits) not in lookup and (tag,int(rank)) not in ids
        ids.add((tag,int(rank)))
        lookup[(tag,*digits)]=int(rank)
    expected=set()
    for tag,a,b,r,t,s in product(('111-012-3','111-013-3'),'02','02','01',('00','10','11'),'01'):
        if r=='1' and t!='00':
            continue
        expected.add((tag,a,'0','1','0','0',r,b,'1','1','1','1',t,'1',s))
    assert set(lookup)==expected and len(lookup)==64
    representatives=Counter()
    for tag,*digits in sorted(lookup):
        vals=dict(zip(axes,digits))
        if tag=='111-012-3':
            for m in (112,280):
                vals[m]=str(quarter(int(vals[m])))
            assert (tag,*vals.values()) in lookup
            assert lookup[(tag,*vals.values())]!=lookup[(tag,*digits)]
            if digits[0]!='0':
                continue
        representatives[tag,vals[270]]+=1
    assert representatives=={('111-012-3','0'):12,('111-012-3','1'):4,
                             ('111-013-3','0'):24,('111-013-3','1'):8}
    print('domain region270 representatives')
    for key,count in sorted(representatives.items()):
        print(*key,count)
    print('total',sum(representatives.values()))
    print('PASS')


if __name__=="__main__":
    check_binary()
    audit(Path(__file__).with_name('residual.txt'))
