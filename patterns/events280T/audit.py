"""Independent integration of the grouped comparison intervals."""
from fractions import Fraction as Q
from functools import cache
from itertools import product

from math import prod
from events280T.check import bound

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def compare(z,caps,a,b,c,n,g):
    mark=z
    cap5,cap7,cap11=(Q(x,1000) for x in caps)
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(cap5,cap7,cap11)))
    U=1-min(1-v,max(0,(Q(a,1000)-cap5)/(1-cap5)))
    B=[max(Q(),(Q(b+i,7)-cap7)/(1-cap7)) for i in range(n+1)]
    C=[max(Q(),(Q(c+i,11)-cap11)/(1-cap11)) for i in range(mark+1)]
    delta=B[1]-B[0] if n else Q()
    leap=C[-1]-C[0]
    assert B[-1]<=1-r and C[-1]<=1-s
    assert all(B[i+1]-B[i]>=delta for i in range(n))
    budget=max(0,cap5-Q(a,1000))/(1-cap5)
    widths=[]
    for _ in range(n):
        change=min(budget,v*Q(4,5))
        widths.append(v-change)
        budget-=change
    assert v<=U and all(0<w<=v for w in widths)

    steps7=[1]*n
    if g:
        assert g*r<=1 and n>=2
        steps7[:g]=[sum(steps7[:g])]
    widths=widths[:len(steps7)]
    increments=[B[k]-B[0] for k in steps7]
    assert sum(increments)<=B[-1]-B[0]

    def complementary(X,Y,Z,d,f):
        parts=increments if d else [Q()]*len(widths)
        assert min(X,Y-sum(parts),Z-f)>=0
        # The X-w terms can be signed before summing the strips.
        return ((Y-sum(parts))*(Z-f)*X
                +sum(d*(Z-f)*(X-w) for w,d in zip(widths,parts))+Y*f*(X-v))

    H,F,P,gain=bound(z,caps,a,b,c,n,g)
    assert H==1-U
    assert P==complementary(U,1-B[0],1-C[0],True,leap)
    for (i,j,k),result in zip(product((0,1),repeat=3),F,strict=True):
        if i or max(v,r,s)==1:
            val=prod(1 if bit or a0==1 else 1-loss/(1-a0)
                     for bit,a0,loss in zip((i,j,k),(v,r,s),(1-U,B[0],C[0])))
        else:
            Y=1 if j else 1-r-B[0]
            Z=1 if k else 1-s-C[0]
            den=(1-v)*(1 if j else 1-r)*(1 if k else 1-s)
            raw=complementary(U-v,Y,Z,not j,0 if k else leap)
            val=max(0,raw)/den
        assert val==result

    steps=sorted({0,U,v,*widths})
    integral=Q()
    for lo,hi in zip(steps,steps[1:]):
        p=(lo+hi)/2
        m=sum(step for step,w in zip(steps7,widths) if p<w)
        l=mark*int(p<v)
        integral+=(hi-lo)*(C[0]*B[m]+B[0]*C[l]-B[0]*C[0])
    assert integral+max(0,Q(a,1000)-1)/(1-cap5)==gain
