"""Check the location of 420, the three-event strips and the pair endpoints."""
from functools import cache
from itertools import product
from math import gcd,prod
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from support101W import audit as previous
from restrict70W import audit as base
from octQ0 import audit as octets
Q=check.Q


def directions(code):
    n=previous.directions(code)
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==420:assert actual=={r for r in range(g) if r%6==4 and r%4==2}
        else:assert actual=={r for r in range(g) if previous.check.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,params):
    assert params==("T30",9,"101L03")
    entry=base.counts(z,t,j,params)
    n=2+int((2*t-10)%gcd(420,32)==0)
    if z:assert n==sum((2*t-10)%gcd(m,32)==0 and (3*j+z-1)%gcd(m,27)==0 for m in (70,210,420))
    assert check.position(z,t,j,0,params)==entry+(n,)
    return entry+(n,)


def test(caps,a,b,c,s,n):
    gam=[Q(1000,1000-h) for h in caps]
    r,v,w=[g/p for g,p in zip(gam,(5,7,11))]
    H,coeff,pure,_=check.cell(1,caps,a,b,c,s,0,n)
    U=1-H
    T=min(U,n*r)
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
                    costs=dict(zip(check.t.prev.bits3,coeff))
                    factor=costs[1,0,0]*(1-v)*(1-w)
                    assert max(point[h,i,j] for i,j in product((0,1),repeat=2))<=factor
                    assert ans-r*factor<=costs[0,0,0]*(1-r)*(1-v)*(1-w)
                endpoints+=1
    return endpoints,T>r,T<U


@cache
def direct(z,caps,entry):
    if z==0:return base.direct(z,caps,entry[:5])
    a,b,c,s,length,n=entry
    assert not s
    d,e,f=[Q(y,1000) for y in caps]
    r,v,w=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    A=1-r,1-v,1-w
    H=max(Q(),(Q(a,1000)-d)/(1-d))
    assert H<=1-r
    U=1-H
    T=min(U,n*r)
    def loss(n,p,t):
        return max(Q(),(Q(n,p)-t)/(1-t))
    def k(i,j):
        return max(Q(),v*w
                   +min(Q(),Q(b+i,7)-e)*w/(1-e)
                   +min(Q(),Q(c+j,11)-f)*v/(1-f))
    B=loss(b,7,e)
    C=loss(c,11,f)
    D=loss(b+1,7,e)-B
    F=loss(c+1,11,f)-C
    baseline=k(0,0)
    L=k(0,1)-baseline
    budget=(1-B-D)*(1-C-F)-k(0,1)
    cross=min(D*F,budget)
    E=min(k(1,0)-baseline,budget-cross)
    assert min(T-r,U-T,E,L,baseline,cross)>=0
    for i,j in product((0,1),repeat=2):
        saving=baseline+E*i+L*j+cross*i*j
        assert 0<=saving<=(1-B-i*D)*(1-C-j*F)
        assert saving<=k(i,j)+D*F*i*j

    def both(X,Y,Z):
        empty=Y*Z-baseline
        on_union=(Y-D)*Z-baseline-E
        on_both=(Y-D)*(Z-F)-baseline-E-L-cross
        return max(Q(),(X-T)*empty+(T-r)*on_union+r*on_both)
    pure=both(U,1-B,1-C)
    widths={}
    for i,j,l in octets.bits:
        X,Y,Z=(width if bit else width-deduction for width,bit,deduction in zip(A,(i,j,l),(H,B,C)))
        if not all(A):
            q=prod(s/t if t else Q(1) for s,t in zip((X,Y,Z),A))
        elif not j and not l:
            if not i:q=both(X,Y,Z)/prod(A)
            else:q=max(Q(),Y*Z-baseline)/(A[1]*A[2])
        elif not i and not j:q=max(Q(),((X-T)*Y+T*(Y-D))*Z)/prod(A)
        elif not i and not l:q=max(Q(),((X-r)*Z+r*(Z-F))*Y)/prod(A)
        else:q=X*Y*Z/prod(A)
        widths[i,j,l]=q
    assert (H,tuple(widths.values()),pure,0)==check.cell(z,caps,*entry)
    return H,widths,pure,Q()


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    how,(_,_,union)=check.request(key,code,check.cut)
    if z!=1:
        assert how==("T" if z==0 else "-")
        return
    plus,plain=union
    v=Q(200,1000-d)
    rows=[]
    for q in range(u,8,2**(l-1)):
        a,b,c,s,length,n=counts(z,q,0,code[-3:])
        U=min(Q(1),Q(1000-a,1000-d))
        T=min(U,n*v)
        assert v<=T<=U
        rows.append((T-v,U-T))
    for k in range(l,5):
        h=2**(4-k)
        for t in (0,1):
            values=sorted((x[t] for x in rows),reverse=True)[h//2:h]
            expected=sum(values)/len(values)
            for j in (0,1):
                assert expected==(plain[j][k-1] if t else 1-v-plus[j][k-1])


if __name__=="__main__":
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.counts=lambda z,t,j,case:counts(z,t,j,code[14:])
    octets.direct=direct
    expected=[]
    profiles=set()
    addresses=cells=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        addresses+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        for key in keys:
            _,z,l,u,d,e,f,order=key
            cells+=octets.compare(z,l,u,(d,e,f),code)
            strips(key,code)
            assert check.request(key,code,check.cut)[0]==("-" if z else "F" if tag[0]=="F" else "T")
            if z==1:
                for t,j in product(range(u,16,2**(l-1)),range(9)):
                    entry=counts(z,t,j,code[14:])
                    profiles.add(((d,e,f),*entry[:4],entry[-1]))
        expected.append((tag,len(keys)))
    print("tests",sum(n for _,n in expected),"projections",addresses,"cells",cells)
    print("event profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in sorted(profiles)))
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,*_ in rows]
        assert all(int(r)>0 for t,n,r in rows)
        print(mode,min((int(r),t) for t,n,r in rows))
    print("PASS")
