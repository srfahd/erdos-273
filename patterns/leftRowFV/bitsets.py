from collections import Counter
from itertools import product
from functools import cache
if __package__:
    from . import check as m
else:
    import check as m
from even250FV.bitsets import row,lift

if not __debug__:
    raise RuntimeError("Enable assertions")


def classify(q,p,h):
    if p<0:return '3D'
    if q!=1 and h==2:return None
    if not q:return 'O6'
    if row[-1]&(1<<p) and not (lift[0]|lift[1])&(1<<p):kind='N'
    else:kind='W' if row[2]&(1<<p) else 'S'
    return kind+('D' if q==1 else '6')


@cache
def profile(tag,z,t,j):
    return m.position(z,t,j,0,m.code_for(tag)[14:])


def run():
    m.install()
    count=Counter()
    tot=0
    for q,p,h in product(range(4),range(-2,125),(2,3)):
        u=q if q!=2 else 0
        branch=classify(u,p,h)
        if not branch:continue
        tag=str(u)+branch
        count[tag]+=27
        bit=1<<p if p>=0 else 0
        for z,t,j in product((0,1),range(16),range(9)):
            x=t^2 if q==2 and not t%2 else t
            a,b,c,s,omit,odd,_=profile(tag,z,x,j)
            assert not omit
            assert odd==t%2 and b==(t%2==0)+z*(1+(j%3==0)) and c==1+z+(t%4==q)
            sets=[row[0], row[1] if not z else 0, row[2] if t%4==1 else 0,
                  row[3] if odd and not z else 0, row[h] if not z and j==0 else 0,
                  lift[0] if not z else 0,lift[1] if odd else 0,bit]
            all5=0
            for v in sets:all5|=v
            assert a+s==sum(8*v.bit_count() for v in sets)
            assert 8*all5.bit_count()<=a
            r=m.prev.reduction(tag,z,0,odd)
            assert 0<=r<=11 and (row[-1]&~all5).bit_count()<=25-r
            assert a<=688 or a in (880,888) and 1000-a<=8*(25-r)
            if s>=200:
                assert sets[4] and sets[4]&~(sets[2]|sets[3])==0
                sets[4]=0
            if s%200:
                assert s%200==8 and bit and bit&~(sets[0]|sets[1]|sets[2]|sets[3]|sets[5]|sets[6])==0
                sets[-1]=0
            assert a==sum(8*v.bit_count() for v in sets)
            tot+=1
    assert set(count)==set(m.tags)
    print("placements",sorted(count.items()))
    print("bitsets checked",tot)
    N=0
    for tag,i,j,z,t,y in product(m.tags,range(3),range(9),range(2),range(16),range(9)):
        # Different translations on the two subtrees of Z/27Z.
        jnew=(y-(i if z else j))%9
        a,b,c,s,omit,odd,_=profile(tag,z,t,jnew)
        assert b==(t%2==0)+z*(1+(y%3==i))
        nominal=sum((200,240*(not z),odd*(40+200*(not z)),200*(t%4==1),8*(tag[1]!='3')))
        assert a+s-nominal==200*int(not z and y==j)
        N+=1
    print("translated profiles",N)
    print("PASS")


if __name__=="__main__":
    run()
