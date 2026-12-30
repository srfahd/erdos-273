"""Physical coefficients for a grouped event with up to three marked labels."""
from fractions import Fraction as Q
from functools import cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def bound(z,caps,a,b,c,n,g):
    d,e,f=caps
    assert z in (0,1) and 0<=b<=b+n<=6 and 0<=c<=c+z<=10
    assert g in (0,2,3) and (not g or n>=2)
    v,x,y=(Q(1000,t*(1000-r)) for t,r in zip((5,7,11),caps))
    alpha=1-v,1-x,1-y
    U=1-Q(max(0,min(a,800)-d),1000-d)
    def B(i):
        return Q(max(0,1000*(b+i)-7*e),7*(1000-e))
    def C(i):
        return Q(max(0,1000*(c+i)-11*f),11*(1000-f))
    def w(i):
        return Q(200-min(160,max(0,d-a-160*(i-1))),1000-d)
    assert g*x<=1
    group=min(n,g) if g else 1
    D=B(1)-B(0)
    F=C(z)-C(0)
    J=Q()
    if n:
        J=(B(group)-B(0))*w(1)+D*sum(w(i) for i in range(2,n-group+2))
    K=v*F
    cross=J*F

    def high(i,j,k):
        X,Y,Z=[Q(1) if bit or not w0 else 1-a0/w0
               for bit,a0,w0 in zip((i,j,k),(1-U,B(0),C(0)),alpha)]
        if not all(alpha):
            return X*Y*Z
        amount=X*Y*Z
        if not i and not j:
            amount-=J*Z/(alpha[0]*alpha[1])
        if not i and not k:
            amount-=K*Y/(alpha[0]*alpha[2])
        if not any((i,j,k)):
            amount+=cross/(alpha[0]*alpha[1]*alpha[2])
        return max(Q(),amount)

    pure=U*(1-B(0))*(1-C(0))-J*(1-C(0))-K*(1-B(0))+cross
    assert 0<=pure<=1
    A=Q()
    if n:
        A=w(1)*(B(n)-B(n-group))
        A+=sum(w(i)*(B(n-group+2-i)-B(n-group+1-i)) for i in range(2,n-group+2))
    credit=C(0)*(U*B(0)+A)+B(0)*K+Q(max(a-1000,0),1000-d)
    return 1-U,tuple(high(*bits) for bits in product((0,1),repeat=3)),pure,credit
