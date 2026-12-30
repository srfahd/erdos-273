"""Reconstruct the physical marks and the rank bounds in region 1."""
from collections import Counter
from functools import cache
from itertools import product
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m


bits=tuple(product((0,1),repeat=3))


@cache
def direct(tag,qq,caps,t,j):
    q=t%4
    a=208+40*(q%2)+200*(q==1)+200*(tag!="3N0" and j==int(tag=="3NC"))
    b=1+(q%2==0)+(t%8==0)+(j%3==0)
    c=2+(q==3)
    g=1+(q!=qq)
    assert 1<=g<=2 and b+g<=6
    d,e,f=caps
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    U=min(Q(1),Q(1000-a,1000-d))
    V=min(Q(1),(7-b)*r)
    W=min(Q(1),(11-c)*w)
    R=min(Q(1),(7-b-g)*r)
    L=min(Q(1),(11-c-int(tag=="3N0"))*w)
    if d<=208+40*(q%2):
        digits={x for x in range(125) if x%5==4}
        digits.remove(9)
        if q%2:digits={x for x in digits if x%25!=4}
        T=v*len(digits)/25
    else:T=v*(1-Q(min(160,max(0,d-a)),200))
    assert 0<T<=v<=U
    def product_bound(x,y,p,h,k):
        return (x-v)*y*h+(v-T)*y*k+T*p*k
    pure=product_bound(U,V,R,W,L)
    high={}
    for i,k,l in bits:
        y,p=(1,1) if k else ((V-r)/(1-r),(R-r)/(1-r))
        h,o=(1,1) if l else ((W-w)/(1-w),(L-w)/(1-w))
        high[i,k,l]=y*h if i else max(Q(),product_bound(U-v,y,p,h,o)/(1-v))
    return 1-U,high,pure


def mean(x):
    return sum(x,Q())/len(x)


def compare(tag,qq,code,k):
    _,z,l,u,d,e,f,_=k
    assert z==1
    caps=d,e,f
    ts=[t for t in range(16) if (t-u)%2**(l-1)==0]
    rows=[[direct(tag,qq,caps,t,j) for t in ts] for j in range(9)]
    bands,high,pure=m.factors(1,l,u,caps,code,qq)
    for a in range(l,5):
        ranks=[min(4,5-i.bit_length()) for i in range(len(ts))]
        def band(vals):
            return mean([t for i,t in enumerate(vals) if ranks[i]==a])
        mixed=sorted(band(sorted(t[0] for t in row)) for row in rows)
        assert bands[0][a-1]==min(mixed) and bands[1][a-1]==mean(mixed[3:])
        for key in bits:
            vals=sorted(band(sorted((t[1][key] for t in row),reverse=True)) for row in rows)
            assert high[key,a,False]>=max(vals) and high[key,a,True]>=mean(vals[:6])
    for a in range(1,6):
        physical=[max(mean([t[2] for i,t in zip(ts,row) if (2*i-x)%2**a==0])
                      for x in {2*i%2**a for i in ts}) for row in rows]
        assert pure[min(a,4),False]>=max(physical) and pure[min(a,4),True]>=mean(physical)
    return 9*len(ts)


if __name__=="__main__":
    total=Counter()
    for model in (m.left,m.right):
        model.install()
        for tag,cert in model.weights().items():
            code=model.code_for(tag)
            tests=[k for k,v in cert if k[0]=="p" and k[1]==1]
            for qq in range(4):
                total[tag]+=sum(compare(tag,qq,code,k) for k in tests)
    print("physical cells with multiplicity",sorted(total.items()))
    print("total",sum(total.values()))
    print("PASS")
