"""Audit transports, residual lifts, charge factors and both strip matrices."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd,prod

if __package__:
    from . import check
else:
    import check
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
Q=check.Q

if not __debug__:
    raise RuntimeError("Enable assertions")


def cases():
    codes=Counter()
    for q,i,k,slot in product((3,),range(0,8,2),range(0,8,2),range(32)):
        even=i
        inside=slot%8==2*q
        image=[t if t%2 else t^even for t in range(16)]
        a=image[q]%4
        if inside:
            if image[slot//2]&4 and image[i]%4!=a:
                image=[t^4 if t%4==a else t for t in image]
            if image[slot//2]&8:
                image=[t^8 if t%4==a else t for t in image]
            if image[k]%8==6:
                image=[t^4 if t%4==2 else t for t in image]
        transport(tuple(image))
        assert image[i]%8==0 and a==3
        tag=str(a)+str(image[i]%8)
        tag+=str(image[k]%8 if inside else 9)
        tag+=str(image[slot//2]) if inside else 'X'
        code=check.code_for(tag)
        assert code[0]!=code[1] and code[4:7]==(0,0,0)
        for m,r in ((352,slot if slot%2 else 2*image[slot//2]),(88,2*image[q]),
                    (112,2*image[i]),(336,2*image[k]+16*((1-2*image[k])%3))):
            assert check.allowed(m,r,code,None,check.cut)
        codes[tag]+=1
    assert set(codes)==set(check.cases)
    print("placements",sum(codes.values()),sorted(codes.items()))


@cache
def transport(image):
    assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
               for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
    assert image[1]==1 and image[3]%4==3


def directions(code):
    n=previous.directions(code)
    tag=code[-2]
    for m in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(m,144)
        actual={r for r in range(g) if check.allowed(m,r,code,None,check.cut)}
        if m==352 and tag[3]!='X':assert actual=={2*int(tag[3])}
        elif m==352 and tag[3]=='X':assert actual=={j for j in range(16) if j%8!=2*int(tag[0])}
        elif m==336 and tag[2]!='9':
            assert actual=={x for x in range(4,48,6) if x//2%8==int(tag[2])}
        else:assert actual=={r for r in range(g) if check.prev.allowed(m,r,code,None,check.cut)}
    return n


@cache
def counts(z,t,j,tag):
    code=check.code_for(tag)
    a,b,c=previous.counts(z,t,j,code[-1])
    c+=int(tag[3]!="X" and 2*t%32==2*int(tag[3]))
    if z and tag[2]!="9":b+=int(2*t%16==2*int(tag[2]))
    debit=0
    if not z and not j and (2*t-2)%gcd(40,32)==0:debit=1000//gcd(270,125)
    odd=int((2*t-2)%gcd(100,32)==0)
    entry=a-debit,b,c,debit,odd
    assert entry==check.position(z,t,j,0,code[14:])
    return entry


profiles=set()
@cache
def direct(z,caps,entry):
    a,b,c,s,odd=entry
    if z:
        profiles.add((caps,a,b,c,odd))
        return pair(caps,a,b,c,odd)
    d,e,f=caps
    assert d<=448<=a
    credit=Q(max(0,a+s-d)-max(0,min(a,1000)-d),1000-d)
    if not odd:
        H,widths,pure,_=previous.previous.direct(z,caps,(a,b,c))
    else:
        assert b==0
        v=Q(200,1000-d)
        w=Q(1000,11*(1000-f))
        M=max(Q(),(1000-a)*v/200)
        U=max(M,v)
        W=min(Q(1),w*(11-c))
        def factor(u,r,i):return Q(1) if r==1 or i else (u-r)/(1-r)
        widths={(i,j,k):factor(U,v,i)*factor(W,w,k) if M else Q() for i,j,k in octets.bits}
        H,pure=1-U,M*W
    assert check.cell(z,caps,*entry)==(H,tuple(widths[k] for k in octets.bits),pure,credit)
    return H,widths,pure,credit


@cache
def pair(caps,a,b,c,odd):
    d,e,f=[Q(y,1000) for y in caps]
    r,v,w=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    A=1-r,1-v,1-w
    H=max(Q(),(Q(a,1000)-d)/(1-d))
    assert H<=1-r
    U=1-H
    T=min(U,r*(10-odd)/5)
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
    assert (H,tuple(widths.values()),pure,0)==check.cell(1,caps,a,b,c,0,odd)
    return H,widths,pure,Q()


def strips(key,code,tag):
    _,z,l,u,d,e,f,order=key
    omit,(zone,job,src)=check.request(key,code,check.cut)
    assert zone==z
    if z!=1:
        if z==0:
            assert l>=2
            assert {t%2 for t in range(u,16,2**(l-1))}=={int(omit)}
            if omit:assert order[-1]==70
        return
    assert not omit
    plus,plain=src
    v=Q(200,1000-d)
    rows=[]
    for row in range(9):
        r=[]
        for t in range(u,8,2**(l-1)):
            data=counts(z,t,row,tag)
            m=Q(1000-data[0],1000-d)
            mark=Q(40*(10-data[-1]),1000-d)
            r.append((min(mark,m)-v,max(0,m-mark)))
        rows.append(r)
    for h,table in enumerate((plus,plain)):
        # Sort the two physical products independently, first by column
        # and then by row at each individual column before taking means.
        byrow=[sorted((x[h] for x in r),reverse=True) for r in rows]
        for a in range(l,5):
            n=2**(4-a)
            cols=[sorted(col,reverse=True) for col in zip(*[r[n//2:n] for r in byrow])]
            assert all(col[0]==col[2] and min(col)>=0 for col in cols)
            for b in (0,1):
                vals=[x for col in cols for x in (col[:3] if b==0 else col[3:])]
                mean=octets.mean(vals)
                assert table[b][a-1]==(mean if h else 1-v-mean)


def test(caps,a,b,c,odd):
    gam=[Q(1000,1000-h) for h in caps]
    r,v,w=[g/p for g,p in zip(gam,(5,7,11))]
    H,coeff,pure,_=check.cell(1,caps,a,b,c,0,odd)
    U=1-H
    T=min(U,(10-odd)*r/5)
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


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.prev.t
    octets.direct=direct
    cases()
    full=locations=0
    records=Counter()
    expected=[]
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        locations+=directions(code)
        octets.counts=lambda z,t,j,old:counts(z,t,j,tag)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            strips(key,code,tag)
        expected.append((tag,len(keys)))
        print(tag,len(keys),"omissions",sum(k[1]==0 and k[3]%2 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("profiles",len(profiles),"endpoints",sum(test(*p)[0] for p in profiles))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,x,y,r in rows]
        print(mode,min((int(r),t) for t,n,x,y,r in rows))
        assert all(int(x)+int(y)==int(r)>0 for t,n,x,y,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
