"""Verify the nested marks by enumerating pair maxima and integrating affine bounds."""
from fractions import Fraction as Q
from itertools import product
from math import prod
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def test(z,caps,entry):
    a,b,c,s,width,mode=entry
    assert z in (0,1) and not s
    assert mode in (("P","S") if z else ("P","R"))
    assert not z or a<=488
    d,e,f=(Q(x,1000) for x in caps)
    r,v,w=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    A=1-r,1-v,1-w
    U=min(Q(1),max(r,(1-Q(a,1000))/(1-d)))
    if z:
        T=min(2*r,U)
        M=max(r/5,min(r,(Q(a+200,1000)-d)/(1-d))) if mode=="S" else Q()
        N=r
    else:
        assert d<=Q(a,1000) and width in (0,200)
        assert mode!="R" or width==200
        T=r if width else Q()
        M=T if mode=="R" else Q()
        N=Q()
    assert 0<=M<=T<=U and N<=T
    # i counts initial conditions on 7, j records the condition at 11.
    states=sorted({0,int(T>0),int(T>0)+int(M>0)})
    if mode=="R":states=[0,2]
    x=[1-(7-b-i)*v for i in range(3)]
    y=[1-(11-c-j)*w for j in range(2)]
    B=[max(Q(),t) for t in x]
    C=[max(Q(),t) for t in y]
    assert B[states[-1]]<=A[1] and C[z]<=A[2]
    expected=check.cell(z,caps,*entry)
    h5,coeff,pure,credit=expected
    assert 1-h5==U
    costs=dict(zip(product((0,1),repeat=3),coeff,strict=True))
    def k(i,j):return max(Q(),v*w+min(0,x[i])*w+min(0,y[j])*v)
    base=extra=left=unused=Q()
    if z:
        base=k(0,0)
        left=k(0,1)-base
        cap=(1-B[states[-1]])*(1-C[1])-k(0,1)
        pair=(B[states[-1]]-B[0])*(C[1]-C[0])
        extra=min(k(1,0)-base,max(Q(),cap-pair))
        unused=max(Q(),pair-cap)
        assert min(base,extra,left,cap)>=0

    def affine(h,i,j):
        Y=1-B[0]-h*v
        Z=1-C[0]-h*w
        # The second condition on 7 only occurs inside the first.
        return (Y*Z-base-Z*(B[i]-B[0])-extra*int(i>0)
                -j*(Y*(C[1]-C[0])+left-unused))

    for i,j in product(states,range(z+1)):
        price=max(p*x[i]+q*y[j]+z*min(v,q)*min(w,p)
                  for p,q in product((0,w,1),(0,v,1)))
        price+=B[0]*C[0]-C[0]*B[i]-B[0]*C[j]
        pure_cap=affine(0,i,j)
        assert pure_cap>=max(Q(),1-price)
        # Subtract the same trimming from the signed pair at zero ranks.
        trim=(1-B[i])*(1-C[j])-pure_cap
        assert (A[1]-B[i])*(A[2]-C[j])-trim==affine(1,i,j)
        assert trim>=0
        for h in (0,1):
            assert affine(h,i,0)>=affine(h,i,j)
            assert all(affine(h,q,j)>=affine(h,i,j) for q in states if q<=i)

    endpoints=sorted({Q(),T,M,N,U})
    totals=[Q(),Q()]
    savings=Q()
    checked=0
    for lo,hi in zip(endpoints,endpoints[1:]):
        i,j=int(hi<=T)+int(hi<=M),int(hi<=N)
        assert i in states
        savings+=(hi-lo)*(C[0]*B[i]+B[0]*C[j]-C[0]*B[0])
        for h in (0,1):
            totals[h]+=(hi-lo)*affine(h,i,j)
            if not h:assert totals[h]<=pure
            elif all(A):
                top=costs[1,0,0]*A[1]*A[2]
                assert top>=affine(h,i,j)
                assert totals[h]-r*top<=costs[0,0,0]*prod(A)
            checked+=1
    assert pure==totals[0] and savings==credit
    for bits,got in costs.items():
        i,j,l=bits
        X,Y,Z=[a if q else a-t for a,q,t in zip(A,bits,(h5,B[0],C[0]))]
        if not all(A):
            ref=prod(x/y if y else Q(1) for x,y in zip((X,Y,Z),A))
        elif j==l==0:
            den=A[1]*A[2]
            start=max(Q(),affine(1,0,0))
            ref=start/den if i else max(Q(),totals[1]-r*start)/prod(A)
        else:
            amount=X*Y*Z
            if not i and not j:
                amount-=Z*((T-M)*(B[1]-B[0])+M*(B[2]-B[0]))
            if not i and not l:amount-=Y*N*(C[1]-C[0])
            ref=max(Q(),amount)/prod(A)
        assert ref==got,(bits,entry,caps,ref,got)
    return checked
