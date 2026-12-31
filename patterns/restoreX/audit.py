"""Check normalized positions, individual counts at 7 and 11 and the intersection credit."""
from fractions import Fraction as Q
from collections import Counter,defaultdict
from functools import cache
from math import gcd,lcm,ceil
from itertools import product
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from small280V import audit as parity
from batch420DV.audit import coefficients
from quarterDistinctV import audit as previous
from octQ0 import audit as octets
stats=Counter()


def addresses(tag,code):
    h,u=map(int,(tag[0],tag[3]))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*h),100:(4,2),112:(16,2*u),240:(2,0),250:(2,0),
            280:(4,0)}
    zones={n:{0} for n in (30,60,150)}
    zones.update({n:{4} for n in (42,66,126,210,330,378,462)})
    zones[198]={4}
    zones[270]={5}
    zones[336]={4}
    binary[336]=(4,0)
    zones[540]={0,4,5}
    zones[396]={4}
    binary[396]=(4,2*int(tag[4]))
    if tag[6]=="I":binary[352]=(16,6)
    support={}
    for line in (check.source.here/"signed.txt").read_text().splitlines():
        if line.startswith("m "):continue
        row=line.split()
        if row[0].isdigit():
            n,d,*rest=map(int,row)
            support[n]=(d,set(rest))
    assert len(support)==14 and support[336]==(12,{0,4,5,10,11})
    for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        g=gcd(144,n)
        k,j=binary.get(n,(1,0))
        d,S=support.get(n,(1,{0}))
        desired={x%g for x in range(j,144,k) if x%6 in zones.get(n,range(6))
                 and x%d in S and (n!=420 or x%12 in (0,4,10))}
        if n==180 and tag[5]!="N":
            desired={v for v in desired if (v%12==0)==(tag[5]=="H")}
        if n==352 and tag[6]=="X":desired={v for v in desired if v%8!=6}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,check.cut)}
        stats['addresses']+=g


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=parity.counts(z,t,j,tag[:4])
    assert not s
    h,y=map(int,(tag[4],tag[-1]))
    v=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    r=next(k for k in range(0,18,2) if (k-1-3*y)%9==0)
    c+=int((v-r)%gcd(198,864)==0)
    r=next(k for k in range(2*h,36,4) if (k-1-3*y)%9==0)
    c+=int((v-r)%gcd(396,864)==0)
    if tag[5]=="H" and v%gcd(864,180)==0:a+=200
    if tag[6]=="I" and (v-6)%gcd(864,352)==0:c+=1
    if (v-28)%gcd(864,378)==0:b=min(4,b+1)
    assert b<=4 and c<=6
    args=(a-8,b,c,omit)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


@cache
def direct(z,caps,entry):
    a,b,c,omit=entry
    if not z:
        result=parity.direct(z,caps,(a+8,b,c,0,omit))
    else:
        assert not omit
        H,T,P=coefficients(z,caps,a+8,b,c,0,1)
        d,e,f=caps
        v=Q(200,1000-d)
        V=lambda k:max(Q(),Q(1000*k-7*e,7*(1000-e)))
        L=lambda k:max(Q(),Q(1000*k-11*f,11*(1000-f)))
        W=min(v,max(v/5,Q(208+a-d,1000-d)))
        assert 0<=W<=v<=1-H
        def gain(i,j):
            return L(c)*V(i)+V(b)*L(j)-V(b)*L(c)
        credit=(W*gain(b+2,c+1)+(v-W)*gain(b,c+1)
                +(1-H-v)*gain(b,c))
        assert credit>=0
        result=H,dict(zip(octets.bits,T)),P,credit
    x,W,y,h=result
    assert check.cell(z,caps,*entry)==(x,tuple(W[k] for k in octets.bits),y,h)
    return result


core,P=check.core,check.P


def verify(stage):
    z,shape=check.shapes[stage]
    current,fees=core.geometry(z,1,0,check.cut)
    assert shape==current
    raw={(x,y) for y,w in enumerate(shape[0]) for x in range(w)}
    assert len(raw)=={'S':1026,'G':1728,'F':2538}[stage]
    # The upper price of a pure modulus is its compressed intersection.
    for d,cost in fees.items():
        w=256//gcd(d,256)
        h=243//gcd(d,243)
        total=sum(x<w and y<h for x,y in raw)
        assert cost==ceil(Q(total*core.S,lcm(d,P)))
    # Enumerate the fine rank blocks of a half, then take the
    # averages and the three maxima within each capped block.
    def rank(x,p,k):
        return max(i for i in range(k+1) if x<p**(k-i))
    col=[rank(x,2,8) for x in range(128)]
    row=[rank(y,3,5) for y in range(243)]
    count=Counter((col[x],row[y]) for x,y in raw)
    area=Counter(product(col,row))
    assert {k:(n,area[k]) for k,n in count.items()}==core.histogram(shape,8,5)
    groups=defaultdict(list)
    for i,j in area:groups[min(i,4),min(j,2)].append((i,j))
    matrix=Counter()
    for (a,b),block in groups.items():
        size=sum(area[k] for k in block)
        for h,t in product(range(1+(a==4)),range(1+(b==2))):
            used,total=Counter(),Counter()
            for i,j in block:
                total[i*h,j*t]+=area[i,j]
                used[i*h,j*t]+=count[i,j]
            v=size*max(Q(used[q],n) for q,n in total.items())
            for x,y in product(range(h+1),range(t+1)):
                matrix[min(a,3)+x,min(b,1)+y]+=(-1)**(x+y+h+t)*v
    F=core.refined_profile(shape)
    for k,block in groups.items():
        assert F[k]*sum(area[j] for j in block)==matrix[k]
    print(stage,'area',len(raw),'pure fees',len(fees),'fine blocks',len(count),'capped blocks',len(groups))


def run():
    old=check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    pending=set()
    for q,i in ("00","02","30"):
        for h in "01":
            suffix=("HI","OI","NX") if q+h=="31" else ("Hx","Ox")
            for u in suffix:
                pending.update(q+"XL"+i+h+u+y for y in "1")
    assert len(pending)==13
    expected=[]
    for stage in check.shapes:
        check.restore(old,stage)
        verify(stage)
        cases=set(pending)
        for tag,cert in check.weights(stage):
            code=check.code_for(tag)
            addresses(tag,code)
            cases.remove(tag)
            keys=[key for key,w in cert if key[0]=="p"]
            expected.append((stage,tag,len(keys)))
            octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
            for key in keys:
                _,z,l,u,d,e,f,order=key
                stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
                if not z and l>=3 and u%4==1:
                    w,fixed,(region,depths,job)=check.request(key,code,check.cut)
                    assert w==88 and fixed==(10,30,40,60,100,150,250)
                    assert not depths and order[-1]==70
                    stats["clipped"]+=1
        assert not cases
    print("cases",len(expected),"tests",sum(n for _,_,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/(mode+".txt")).read_text().splitlines()[1:40]]
        assert expected==[(stage,k,int(n)) for stage,k,n,*_ in rows]
        assert all(int(b)+int(c)==int(v) for stage,k,n,b,c,v,*_ in rows)
        assert all("excluded" not in row for row in rows)
        print(mode,"active",len(rows))
    print("PASS")


if __name__=="__main__":run()
