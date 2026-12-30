"""Verify the union of marks against the explicit two-axis maximum.

For each distinct input in the certificates, check the selected pair cap at
every pair of event indicators. Then maximize over the sizes and overlap
of the enlarged events by testing all endpoints, including short masses.
"""
from fractions import Fraction as Q
from itertools import product
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def profiles():
    check.install()
    cells=set()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,wt in cert:
            if k[:2]!=["p",1]:continue
            _,_,l,u,d,e,f,_=k
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    a,b,c=check.position(1,t,j,0,code)
                    cells.add(((d,e,f),a,b,c))
    return sorted(cells)


def test(caps,a,b,c):
    gam=[Q(1000,1000-h) for h in caps]
    r,v,w=[g/p for g,p in zip(gam,(5,7,11))]
    H,coeff,pure,_=check.cell(1,caps,a,b,c)
    U=1-H
    T=min(U,2*r)
    assert r<=T<=U<=1
    x=[1-(7-b-i)*v for i in (0,1)]
    y=[1-(11-c-i)*w for i in (0,1)]
    B,G=[max(Q(),u) for u in x]
    C,J=[max(Q(),u) for u in y]
    D,F=G-B,J-C
    def k(i,j):return max(Q(),v*w+min(0,x[i])*w+min(0,y[j])*v)
    base=k(0,0)
    L=k(0,1)-base
    available=(1-G)*(1-J)-base-L
    cross=min(available,D*F)
    E=min(available-cross,k(1,0)-base)
    assert min(cross,E,L,base)>=0
    point={}
    for i,j in product((0,1),repeat=2):
        price=max(s*x[i]+t*y[j]+min(v,t)*min(w,s)
                  for s,t in product((0,w,1),(0,v,1)))
        price+=B*C-B*max(0,y[j])-C*max(0,x[i])
        for h in (0,1):
            p=(1-B-h*v-i*D)*(1-C-h*w-j*F)-base-i*E-j*L-i*j*cross
            if h==0:assert p>=max(0,1-price)
            point[h,i,j]=p
    endpoints=0
    for m in {0,r,T,U,min(T+r,U)}:
        A,N=min(T,m),min(r,m)
        for joint in {max(0,A+N-m),min(A,N)}:
            for h in (0,1):
                ans=sum(size*point[h,i,j] for i,j,size in
                        ((1,1,joint),(1,0,A-joint),(0,1,N-joint),(0,0,m-A-N+joint)))
                if h==0:
                    assert ans<=pure
                elif max(r,v,w)<1:
                    costs=dict(zip(check.six.bits3,coeff))
                    factor=costs[1,0,0]*(1-v)*(1-w)
                    assert max(point[h,i,j] for i,j in product((0,1),repeat=2))<=factor
                    assert ans-r*factor<=costs[0,0,0]*(1-r)*(1-v)*(1-w)
                endpoints+=1
    return endpoints,T>r,T<U


if __name__=="__main__":
    entries=profiles()
    values=[test(*c) for c in entries]
    print("profiles",len(entries),"pair patterns",4*len(entries))
    print("endpoint checks",sum(x for x,_,_ in values))
    print("T > r",sum(y for _,y,_ in values),"T < U",sum(z for _,_,z in values))
    print("PASS")
