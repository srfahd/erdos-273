from collections import Counter
from itertools import product
from functools import cache
if __package__:
    from . import check as m
else:
    import check as m

if not __debug__:
    raise RuntimeError("Enable assertions")


def digit(w,k):
    return sum(1<<n for n in range(125) if n%k==w)


row=[digit(i,5) for i in range(5)]
lift=(digit(4,25),digit(9,25))
ALL=(1<<125)-1


def classify(q,p):
    if p<0:return '3'
    if row[-1]&(1<<p) and not (lift[0]|lift[1])&(1<<p):return 'N'
    if q!=3:return 'C'
    return 'W' if row[2]&(1<<p) else 'S'


@cache
def profile(tag,z,t,j):
    return m.position(z,t,j,0,m.code_for(tag)[14:])


def run():
    m.install()
    count=Counter()
    tot=0
    for q,p in product((0,2,3),range(-2,125)):
        branch=classify(q,p)
        tag=str(3 if q==3 else 0)+branch+"9"
        count[tag]+=27
        bit=1<<p if p>=0 else 0
        for z,t,j in product((0,1),range(16),range(9)):
            # Use a permutation of the two even quarters when the digit of 88 is 2.
            u=t^2 if q==2 and not t%2 else t
            a,b,c,s,omit,odd,_=profile(tag,z,u,j)
            assert odd==t%2 and b==(t%2==0)+z*(1+(j%3==0)) and c==1+z+(t%4==q)
            sets=[row[0], row[1] if not z else 0, row[2] if t%4==1 else 0,
                  row[3] if odd and not z else 0, row[4] if not z and j==0 else 0,
                  lift[0] if not z else 0,lift[1] if odd else 0,bit]
            assert bool(sets[4])==omit
            all5=0
            for x in sets:all5|=x
            assert a+s==sum(8*x.bit_count() for x in sets)
            assert 8*all5.bit_count()<=a
            if a>=1000:assert all5==ALL
            if omit:assert not row[-1]&~all5
            else:
                r=m.reduction(tag,z,0,odd)
                assert 0<=r<=11 and (row[-1]&~all5).bit_count()<=25-r
            if s%40:
                assert s%40==8 and bit and bit&~(sets[0]|sets[1]|sets[2]|sets[3]|sets[4]|sets[5]|sets[6])==0
                sets[-1]=0
            if omit:
                assert not (sets[5]|sets[6])&~sets[4]
                sets[5]=sets[6]=0
            assert a==sum(8*x.bit_count() for x in sets)
            tot+=1
    assert set(count)==set(m.tags)
    print("placements",sorted(count.items()))
    print("bitsets checked",tot)
    print("PASS")


if __name__=="__main__":
    run()
