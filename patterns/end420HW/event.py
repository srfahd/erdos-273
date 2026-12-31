"""Check all joint states of the union, the extra event and the mark of 330."""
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
    assert mode in (("P","U") if z else ("P",))
    d,e,f=(Q(x,1000) for x in caps)
    r,v,w=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    A=1-r,1-v,1-w
    U=min(Q(1),max(r,(1-Q(a,1000))/(1-d)))
    if z:
        T=min(2*r,U)
        M=max(r/5,min(r,(Q(a+200,1000)-d)/(1-d))) if mode=="U" else Q()
        N=r
    else:
        assert d<=Q(a,1000) and width in (0,200)
        T=r if width else Q()
        M=N=Q()
    assert 0<=M<=N<=T<=U
    # i counts the union, j the mark of 330 and p the extra mark of 420.
    x=[1-(7-b-i)*v for i in range(3)]
    y=[1-(11-c-j)*w for j in range(2)]
    B=[max(Q(),t) for t in x]
    C=[max(Q(),t) for t in y]
    D,F=B[1]-B[0],C[1]-C[0]
    assert B[1+int(M>0)]<=A[1] and C[z]<=A[2]
    h5,coeff,pure,credit=check.cell(z,caps,*entry)
    assert 1-h5==U
    assert len(coeff)==8
    costs=dict(zip(product((0,1),repeat=3),coeff))
    def k(i,j):return max(Q(),v*w+min(0,x[i])*w+min(0,y[j])*v)
    base=extra=left=unused=Q()
    if z:
        base=k(0,0)
        left=k(0,1)-base
        cap=(1-B[1])*(1-C[1])-k(0,1)
        extra=min(k(1,0)-base,max(Q(),cap-D*F))
        unused=max(Q(),D*F-cap)
        assert min(base,extra,left,cap)>=0

    def affine(h,i,j,p):
        Y=1-B[0]-h*v
        Z=1-C[0]-h*w
        return (Y*Z-base-i*(Z*D+extra)-j*(Y*F+left-unused)
                -p*D*(Z-F))

    for i,j,p in product(range(1+int(T>0)),range(z+1),range(1+int(M>0))):
        price=max(g*x[i+p]+h*y[j]+z*min(v,h)*min(w,g)
                  for g,h in product((0,w,1),(0,v,1)))
        price+=B[0]*C[0]-C[0]*B[i+p]-B[0]*C[j]
        pure_cap=affine(0,i,j,p)
        assert pure_cap>=max(Q(),1-price)
        # Work with the weaker discount B[0]+(i+p)D before trimming.
        loss=B[0]+(i+p)*D
        assert loss<=B[i+p]
        trim=max(Q(),(1-loss)*(1-C[j])-pure_cap)
        assert (A[1]-loss)*(A[2]-C[j])-trim<=affine(1,i,j,p)
        for h in (0,1):
            assert all(affine(h,i,j,p)<=affine(h,I,J,P)
                       for I,J,P in ((0,j,p),(i,0,p),(i,j,0)))

    # Integration of the affine bound uses only three marginal masses.
    # Taking initial intervals for this linear calculation prescribes no overlap.
    endpoints=sorted({Q(),T,M,N,U})
    totals=[Q(),Q()]
    savings=Q()
    checked=0
    for lo,hi in zip(endpoints,endpoints[1:]):
        i,j,p=int(hi<=T),int(hi<=N),int(hi<=M)
        savings+=(hi-lo)*(C[0]*B[i]+B[0]*C[j]-C[0]*B[0])
        for h in (0,1):
            totals[h]+=(hi-lo)*affine(h,i,j,p)
            if not h:assert totals[h]<=pure
            elif all(A):
                top=costs[1,0,0]*A[1]*A[2]
                assert top>=affine(h,i,j,p)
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
            start=max(Q(),affine(1,0,0,0))
            ref=start/den if i else max(Q(),totals[1]-r*start)/prod(A)
        else:
            amount=X*Y*Z
            if not i and not j:amount-=Z*(T+M)*D
            if not i and not l:amount-=Y*N*F
            ref=max(Q(),amount)/prod(A)
        assert ref==got,(bits,entry,caps,ref,got)
    return checked
