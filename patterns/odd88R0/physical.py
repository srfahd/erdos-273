"""Direct physical counts, complements and mixed integration over all ninths of 378."""
from collections import Counter
from functools import cache
from math import gcd

if __package__:
    from . import check
else:
    import check
from joint378.physical import compare

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def physical(tag,z,t,j,k):
    bits,x,y,key=tag.split("-")
    r,i,d,w,s=map(int,key)
    h=int(bits[1])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2,0),126:(0,1),
            88:(2*r,0),250:(0,0),270:(0,0),330:(0,1),378:(0,1+3*k)}
    if i<3:points[198]=(0,1+3*i)
    if d<2:points[420]=(2*d,0)
    if w<2:
        assert s in (0,1)
        points[396]=(2*w,1+3*s)
    else:
        assert w==s==8
    if str(t%4) in x:points[150]=(0,0)
    if str(t%4) in y:points[210]=(0,1)
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0]
    assert live.count(55)==z
    a=sum(1000//x for x in live if x in (5,25,125))
    b,c,n=(live.count(x) for x in (7,11,35))
    assert b<=4 and c+z<=6 and 1<=n<=2
    return a,b,c,n


def run():
    check.install()
    uses=Counter()
    weights=check.certificates()
    check.validate(weights)
    for tag in weights:
        code=check.code_for(tag)
        for key,w in weights[tag]:
            if key[0]!='p' or key[1]>=2:
                continue
            _,z,l,u,d,e,f,_=key
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    for k in (range(9) if z else (9,)):
                        row=physical(tag,z,t,j,k)
                        assert row==check.position(z,t,j,k,code[7:])
                        uses[z,row[-1]]+=1
                        compare(z,(d,e,f),*row)
    print("region and marks",sorted(uses.items()))
    print("positions",physical.cache_info().currsize,"with multiplicity",sum(uses.values()))
    print("physical profiles",compare.cache_info().currsize)
    print("PASS")


if __name__=="__main__":
    run()
