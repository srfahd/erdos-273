"""Independent divisibility, complement expansion and mixed interval integration."""
from collections import Counter
from functools import cache
from math import gcd
import gzip
import json

if __package__:
    from . import check
else:
    import check

from joint378.physical import compare

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def physical(tag,z,t,j,k):
    h=int(tag[1])
    code=check.code_for(tag)
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2,0),
            126:(0,1),250:(0,0),270:(0,0),330:(0,1),
            378:(0,1+3*k)}
    for m in (88,112,240,280,336,420):
        g=gcd(m,144)
        addresses=[i for i in range(g) if check.allowed(m,i,code,None,check.cut)]
        assert addresses
        if len(addresses)==1:
            a=addresses[0]
            assert a%2==0 and (m%3 or a%3 in (0,1))
            points[m]=(a,a%3)
    if tag[-1] in "01":points[198]=(0,1+3*int(tag[-1]))
    if t%4!=3:
        points.update({150:(0,0),210:(0,1)})
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0]
    assert live.count(55)==z
    a=sum(1000//x for x in live if x in (5,25,125))
    b,c,n=(live.count(x) for x in (7,11,35))
    return a,b,c,min(n,6-b)


def run():
    check.install()
    uses=Counter()
    for tag in check.tags:
        code=check.code_for(tag)
        for key,w in json.load(gzip.open(check.here/(tag+".gz"))):
            if key[0]!='p' or key[1]>=2:
                continue
            _,z,l,u,d,e,f,_=key
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    for k in ((0,1,2) if z else (9,)):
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
