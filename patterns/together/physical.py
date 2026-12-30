"""Direct physical counts, complements and mixed integration over all ninths of 378."""
from collections import Counter
from functools import cache
from math import gcd

if __package__:
    from . import check
else:
    import check
from fractions import Fraction as Q
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


@cache
def physical(tag,z,t,j,k):
    bits,x,y,key=tag.split("-")
    r,i,d,u,v=map(int,key)
    h=int(bits[1])
    points={10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2*h,0),66:(0,1),70:(0,0),100:(2,0),126:(0,1),
            88:(2*r,0),250:(0,0),270:(0,0),330:(0,1),378:(0,1+3*k)}
    if u<2:points[396]=(2*u,1+3*v)
    if i<3:points[198]=(0,1+3*i)
    if d<2:points[420]=(2*d,0)
    if str(t%4) in x:points[150]=(0,0)
    if str(t%4) in y:points[210]=(0,1)
    live=[gcd(m,385**3) for m,(x,y) in points.items()
          if (2*t-x)%gcd(m,32)==0 and (z+3*j-y)%gcd(m,27)==0]
    assert live.count(55)==z
    a=sum(1000//x for x in live if x in (5,25,125))
    b,c,n=(live.count(x) for x in (7,11,35))
    assert b<=4 and c+z<=6 and 1<=n<=2
    return a,b,c,min(n,6-b)


@cache
def compare(z,caps,a,b,c,n):
    cap5,cap7,cap11=(Q(x,1000) for x in caps)
    v,r,s=(1/(g*(1-x)) for g,x in zip((5,7,11),(cap5,cap7,cap11)))
    U=1-min(1-v,max(0,(Q(a,1000)-cap5)/(1-cap5)))
    B=[max(Q(),(Q(b+i,7)-cap7)/(1-cap7)) for i in range(n+1)]
    C=[max(Q(),(Q(c+i,11)-cap11)/(1-cap11)) for i in range(z+1)]
    delta=B[1]-B[0]
    leap=C[-1]-C[0]
    assert B[-1]<=1-r and C[-1]<=1-s
    assert all(B[i+1]-B[i]>=delta for i in range(n))
    budget=max(0,cap5-Q(a,1000))/(1-cap5)
    widths=[]
    for _ in range(n):
        change=min(budget,v*Q(4,5))
        widths.append(v-change)
        budget-=change
    assert Q(0)<min(widths)<=max(widths)<=v<=U

    grouped=z==1 and n==2 and 2*r<=1
    if grouped:
        delta=B[2]-B[0]
        widths=widths[:1]

    def complementary(X,Y,Z,d,f):
        assert min(X,Y-len(widths)*d,Z-f)>=0
        # The X-w terms can be signed before summing the strips.
        return ((Y-len(widths)*d)*(Z-f)*X
                +sum(d*(Z-f)*(X-w) for w in widths)+Y*f*(X-v))

    H,F,P,gain=check.cell(z,caps,a,b,c,n)
    assert H==1-U
    assert P==complementary(U,1-B[0],1-C[0],delta,leap)
    for (i,j,k),result in zip(check.six.bits3,F,strict=True):
        if i or max(v,r,s)==1:
            val=prod(1 if bit or a0==1 else 1-loss/(1-a0)
                     for bit,a0,loss in zip((i,j,k),(v,r,s),(1-U,B[0],C[0])))
        else:
            Y=1 if j else 1-r-B[0]
            Z=1 if k else 1-s-C[0]
            den=(1-v)*(1 if j else 1-r)*(1 if k else 1-s)
            raw=complementary(U-v,Y,Z,0 if j else delta,0 if k else leap)
            val=max(0,raw)/den
        assert val==result

    steps=sorted({0,U,v,*widths})
    integral=Q()
    for lo,hi in zip(steps,steps[1:]):
        p=(lo+hi)/2
        m=sum(p<w for w in widths)*(2 if grouped else 1)
        l=z*int(p<v)
        integral+=(hi-lo)*(C[0]*B[m]+B[0]*C[l]-B[0]*C[0])
    assert integral+max(0,Q(a,1000)-1)/(1-cap5)==gain


def run():
    check.install()
    uses=Counter()
    weights=check.certificates()
    check.validate(weights)
    for tag in weights:
        code=check.code_for(tag)
        for key,w in weights[tag]:
            if key[0]!='p' or key[1]>=2:
                continue
            _,z,l,u,d,e,f,_=key
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    for k in (range(9) if z else (9,)):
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
