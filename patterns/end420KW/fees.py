"""Re-integrate the 292 individual intersection increments on both regions."""
from collections import Counter,defaultdict
from functools import cache
from fractions import Fraction as Q
from math import gcd,lcm
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check


def verify_types():
    found=[]
    for n in check.core.mixed:
        if n in (22,28,42,66,70,88,112,126,198,210,330,378,396):continue
        if bool(n%7)==bool(n%11):continue
        found.append(n)
        m=n
        for p in (2,3,5,7,11):
            while m%p==0:m//=p
        assert m==1
    assert tuple(sorted(found))==check.labels
    assert set(check.omit)=={280,336,352,420}
    assert len(set(found)-set(check.omit))==292


@cache
def direct(z,a,b,c,d,e,f,mark):
    # Work in units of 1/(1000-d) at five. The minimum column count
    # among the comparison events omits the optional second condition.
    edge=min(1000-d,max(200,1000-a))
    width=min(200,max(40,200+a-d))
    assert edge>=200 and 0<=b<=5 and 0<=c<=6
    end7=min(400,edge) if z else mark
    end11=200*z
    def loss(i,j):
        B=lambda x:max(Q(),1-Q(1000*(7-b-x),7*(1000-e)))
        C=lambda x:max(Q(),1-Q(1000*(11-c-x),11*(1000-f)))
        return B(i)*C(0)+C(j)*B(0)-C(0)*B(0)
    def integral(h,i,j):
        right=edge if h==0 else width if (h,i)==(1,1) else Q(1000,5**h)
        assert 0<right<=edge
        points=sorted({0,end7,end11,right,edge})
        change=Q()
        for u,v in zip(points,points[1:]):
            if v>right:continue
            k=int(v<=end7)
            r=int(v<=end11)
            x=Q(7,7**i) if i else 0
            y=Q(11,11**j) if j else 0
            change+=(v-u)*(loss(k+x,r+y)-loss(k,r))
        return change/(1000-d)
    row=dict(check.rates(z,a,b,c,d,e,f,mark))
    for typ in check.types:
        value=integral(*typ)
        assert value>=0 and value*check.scale//1==row.get(typ,0)
    return row


@cache
def rotations(n):
    h=n
    while h%2==0:h//=2
    while h%3==0:h//=3
    r=n//h
    g=gcd(144,n)
    k=gcd(864,r)
    period=lcm(864,r)
    assert period*k==864*r and k%g==0
    return period,tuple(tuple(tuple(x for x in range(i,864,k) if x%6 in (0,4))
                              for i in range(y,k,g)) for y in range(g))


def audit(keys,code):
    rows=defaultdict(Counter)
    count=Counter()
    for (_,z,l,u,d,e,f,order),weight in keys:
        if z>1:continue
        for t in range(u,16,2**(l-1)):
            for j in range(9):
                x=next(v for v in range(2*t,864,32) if v%27==z+3*j)
                a,b,c,s,mark,mode=check.position(z,t,j,0,code[14:])
                assert s==0 and mark==200*int(z!=0 or j!=0)
                count[z]+=1
                for typ,v in direct(z,a,b,c,d,e,f,mark).items():
                    rows[typ][x]+=weight*v
    costs=check.fees(keys,code,check.allowed,check.position,check.omit)
    assert set(costs)==set(check.labels)-set(check.omit)
    for n,vals in costs.items():
        p,cells=rotations(n)
        row=rows[check.core.mixed[n][2:]]
        assert set(vals)=={y for y in range(gcd(n,144)) if check.allowed(n,y,code,None,check.cut)}
        for y,gain in vals.items():
            assert gain*(p*check.scale)==min(sum(row[x] for x in part) for part in cells[y])
    count["addresses"]=sum(map(len,costs.values()))
    return count


if __name__=="__main__":
    check.install()
    verify_types()
    count=Counter()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        keys=[(k,w) for k,w in cert if k[0]=="p"]
        count.update(audit(keys,code))
    print("cases",len(check.tags),"labels",len(check.labels)-len(check.omit))
    print("cells in R0",count[0],"in R1",count[1])
    print("integrals",direct.cache_info().misses*len(check.types),"address minima",count["addresses"])
    print("PASS")
