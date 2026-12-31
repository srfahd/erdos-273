"""Reconstruct the physical counts, binary transports, projections and strips."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd,prod
from fractions import Fraction as Q

if __package__:
    from . import check
else:
    import check
from rightDistinctW.audit import geometry
from union198 import audit as previous
from octQ0 import audit as octets
from fifth180V import audit3

if not __debug__:
    raise RuntimeError("Enable assertions")



def directions(code):
    case=code[-1]
    q,i=int(case[-1]),int(case[-2])
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,0),70:(2,0),
              88:(8,2*q),100:(4,2),112:(16,2*i),240:(2,0),250:(2,0),
              280:(2,0),336:(4,0),420:(2,0)}
    if code[-2]!=9: binary[336]=(16,2*code[-2])
    zones = {m:{0} for m in (30,60,150)}
    zones.update({m:{4} for m in (42,66,126,198,210,330,336,378,396,462)})
    zones[270]={0} if case[3]=="L" else {4}
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(zones) <= labels
    total=0
    for m in sorted(labels):
        g=gcd(144,m)
        d,a=binary.get(m,(1,0))
        expected={x%g for x in range(a,144,d) if x%6 in zones.get(m,range(6))}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,"555T")}
        total+=g
    return total


def cases():
    codes=Counter()
    for row,third,q,i in product(range(9),range(3),range(4),range(0,8,2)):
        # Normalize the ninth in R0 and the third in R1 independently.
        perm0=[(r-row)%9 for r in range(9)]
        perm1=[(r-third)%9 for r in range(9)]
        assert perm0[row]==perm1[third]==0
        assert all(((a-b)%3==0)==((p[a]-p[b])%3==0)
                   for p in (perm0,perm1) for a,b in product(range(9),repeat=2))
        flip=i if q%2 else q+(i&4)
        image=[(x^flip if x%2==0 else x) for x in range(16)]
        assert image[i] in (0,2)
        assert all(image[k]==k for k in range(1,16,2))
        assert all(((a-b)%n==0)==((image[a]-image[b])%n==0)
                  for a,b,n in product(range(16),range(16),(1,2,4,8,16)))
        for d in "BNW":
            tag=f"L{image[q]%4}{image[i]}{d}"
            code=check.code_for(tag)
            assert check.allowed(270,0,code,None,check.cut)
            assert check.allowed(88,2*(image[q]%4),code,None,check.cut)
            assert check.allowed(112,2*image[i],code,None,check.cut)
            assert code[0:3]==(1,0,1)
            codes[tag]+=1
    assert set(codes)==set(check.tags) and len(codes)==len(check.tags)
    print("placements",sum(codes.values()),"cases",sorted(codes.items()))


@cache
def counts(z,t,j,tag):
    a,b,c=previous.counts(z,t,j,tag)
    if 2*(t-int(tag[-2]))%gcd(112,32)==0:b+=1
    at60=(2*t%4==0 and z==0)
    at40=(2*t%8==2)
    at270=(3*j+z)%27==0
    s=0
    if at270:
        if case[-1]=="B" and at60:s=1000//gcd(270,125)
        if case=="L30W":s=1000//gcd(150,125)
    entry=(a-s,b,c,s,at60 and case[-1]=="N",z==1 and at40 and case[-1]=="W")
    assert entry==check.position(z,t,j,0,check.code_for(case)[14:])
    return entry


def ordinary(caps,entry):
    a,b,c,s,omit,single=entry
    d,e,f=caps
    assert not single and a>=d
    v,r,w=(Q(1000,p*(1000-cap)) for p,cap in zip((5,7,11),caps))
    assert 0<max(v,r,w)<1
    M=min(Q(1),Q(1000-a,1000-d))
    U=max(M,v)
    V=min(Q(1),r*(7-b))
    W=min(Q(1),w*(11-c))
    Y=min(V,r*(7-b-(0 if omit else 1)))
    widths={}
    for i,j,k in octets.bits:
        if i:xy=Q(1) if j else (V-r)/(1-r)
        elif j:xy=(U-v)/(1-v)
        else:
            q=(U-2*v)*(V-r)+v*(Y-r)
            xy=max(Q(),q)/((1-v)*(1-r))
        widths[i,j,k]=xy if k else xy*(W-w)/(1-w)
    pure=M*V*W if omit else ((U-v)*V+v*Y)*W
    credit=Q(max(0,a+s-d)-max(0,a-d),1000-d)
    assert check.cell(0,caps,*entry)==(1-U,tuple(widths.values()),pure,credit)
    return 1-U,widths,pure,credit


@cache
def direct(z,caps,entry):
    if z==0:return ordinary(caps,entry)
    a,b,c,s,omit,single=entry
    assert not s and not omit
    d,e,f=[Q(y,1000) for y in caps]
    r,v,w=(1/(p*(1-x)) for p,x in zip((5,7,11),(d,e,f)))
    A=1-r,1-v,1-w
    H=max(Q(),(Q(a,1000)-d)/(1-d))
    assert H<=1-r
    U=1-H
    T=min(U,(1 if single else 2)*r)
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
        if z==0 and case[-1]=="N":
            cols=list(range(u,8,2**(l-1)))
            assert sum(t%2 for t in cols)=={"full":len(cols),"half":4,"omit":0}[how]
        return
    plus,plain=union
    v=Q(200,1000-d)
    rows=[]
    for q in range(u,8,2**(l-1)):
        a,b,c,s,omit,single=counts(z,q,0,code[-1])
        U=min(Q(1),Q(1000-a,1000-d))
        T=min(U,(2-single)*v)
        assert v<=T<=U
        rows.append((T-v,U-T))
    for k in range(l,5):
        h=2**(4-k)
        for t in (0,1):
            values=sorted((x[t] for x in rows),reverse=True)[h//2:h]
            expected=sum(values)/len(values)
            for j in (0,1):
                assert expected==(plain[j][k-1] if t else 1-v-plus[j][k-1])


def run():
    global case
    check.install()
    octets.geometry=geometry
    octets.check=check.t
    octets.counts=counts
    octets.direct=direct
    cases()
    print("region 3 masks and rank pairs",sum(audit3.audit_masks().values()),audit3.audit_ranks())
    records=Counter()
    locations=full=0
    expected=[]
    for case,cert in check.weights().items():
        code=check.code_for(case)
        counts.cache_clear()
        locations+=directions(code)
        keys=[k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            full+=octets.compare(z,l,u,(d,e,f),code)
            strips(key,code)
        expected.append((case,len(keys)))
        print(case,len(keys),sum(k[1]==1 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,b,c,r in rows]
        print(mode,min((int(r),t) for t,n,b,c,r in rows))
        assert all(int(b)+int(c)==int(r)>0 for t,n,b,c,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
