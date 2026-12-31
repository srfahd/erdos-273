"""Check normalized positions, individual counts at 7 and 11 and the intersection credit."""
from fractions import Fraction as Q
from collections import Counter,defaultdict
from itertools import product
from functools import cache
from math import gcd,lcm,ceil,prod
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from small280V import audit as parity

from quarterDistinctV import audit as previous
from octQ0 import audit as octets
from thirdX import audit as prior
stats=prior.stats
direct=prior.direct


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
    zones[240]={0}
    if tag[5]=="L":zones[1008]={3}
    if tag[5]=="S":binary[336]=(16,2*int(tag[-1]))
    zones[540]={0,4,5}
    zones[396]={4}
    binary[396]=(4,2*int(tag[4]))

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
        if n==180:desired={v for v in desired if v%12==11}
        if n==352:
            desired={v for v in desired if v%8==2*h}
            if tag[:5]=="3XL01":desired={v for v in desired if v%16==6}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,check.cut)},(tag,n,desired)
        stats['addresses']+=g


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=parity.counts(z,t,j,tag[:4])
    assert not s
    h,y=int(tag[4]),1
    v=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    r=next(k for k in range(0,18,2) if (k-1-3*y)%9==0)
    c+=int((v-r)%gcd(198,864)==0)
    r=next(k for k in range(2*h,36,4) if (k-1-3*y)%9==0)
    c+=int((v-r)%gcd(396,864)==0)
    if tag[:5]=="3XL01" and (v-6)%gcd(864,352)==0:c+=1
    if (v-28)%gcd(864,378)==0:b+=1
    if tag[5]=="S" and z and v%16==2*int(tag[-1]):b=min(b+1,5)
    assert b<=5 and c<=6
    args=(a-8,b,c,omit)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


core,P=check.core,256*243


@cache
def profile(cols):
    shape=(tuple(cols),5)
    raw={(x,y) for y,w in enumerate(cols) for x in range(w)}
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
    stats["fine ranks"]+=len(count)
    return {k:matrix[k]/sum(area[j] for j in block) for k,block in groups.items()}


def adjustment(cert,side):
    F,A,B=(profile((47,)*h) for h in (41,14,32))
    result=Counter()
    for k,w in cert:
        if k[0]!="p" or k[1]!=5:continue
        _,_,l,u,d,e,f,order=k
        assert (l,u)==(1,0)
        one=Q(max(0,200-d),1000-d)
        both=Q(max(0,400-d),1000-d)
        assert check.layers(d)==((14,one),(32,both-one))
        width=1-Q(200,1000-d)
        assert 0<=one<=both<=width
        for i in core.cells:
            a,b,r,s,t=i
            if r:continue
            densities=prod(Q(1000,1000-c) if bit else Q(p*(1000-c)-1000,(p-1)*(1000-c))
                           for p,c,bit in zip((7,11),(e,f),(s,t)))
            gross=F[a,b]*width
            reduced=F[a,b]*(width-both)+A[a,b]*one+B[a,b]*(both-one)
            result[core.group(5,i)]+=w*core.mass(i)*Q(5,4)*densities*(gross-reduced)
            stats["high terms"]+=1
    if side=="L":
        for k,w in cert:
            if k[0]!="p" or k[1]!=3 or 7*k[5]>=1000:continue
            _,_,l,u,d,e,f,order=k
            assert l==1 and u in (0,3)
            # The three half-weight columns appear in both weighted profiles.
            gross,reduced=([profile((n,)*27) for n in (28,13)] if u else
                [profile((n,)*27+(3,)*27) for n in (31,16)])
            for i in core.cells:
                a,b,r,s,t=i
                if s:continue
                densities=prod(Q(1000,1000-c) if bit else Q(p*(1000-c)-1000,(p-1)*(1000-c))
                               for p,c,bit in zip((5,11),(d,f),(r,t)))
                discount=Q(1000-7*e,6*(1000-e))
                result[core.group(3,i)]+=w*core.mass(i)*discount*densities*(gross[a,b]-reduced[a,b])
                stats["high terms"]+=1
    assert result==check.correction(cert,side)


def grid():
    for x96,x192 in product(range(11,32,16),range(11,64,16)):
        removed={x for x in range(256) if x%32==x96 or x%64==x192}
        if len(removed)!=12:continue
        for x256,x576 in product(range(3,256,4),range(3,64,4)):
            if x256 in removed or x256%16==3 or x256%64==x576 or x576%8!=7:continue
            free={x for x in range(256) if x%16 in (7,11,15) and x not in removed and x!=x256 and x%64!=x576}
            assert len(free)==31
            narrow={x for x in free if x%16==11}
            assert len(narrow) in (3,4)
            for x1008,y1008 in product(range(3,16,4),(0,3,6)):
                occupied={x for x in free if x%16==x1008 and (y1008==3 or y1008==6 and x in narrow)}
                if len(occupied)>12:
                    assert 15<=len(occupied)<=16 and not occupied&narrow and y1008==3
                    assert x1008%8==7 and x576%16!=x1008
                stats["traces"]+=1
    for u in (0,3):
        shape,fees=core.geometry(3,1,u,check.cut)
        for m,v in fees.items():
            w,h=256//gcd(m,256),243//gcd(m,243)
            if u:
                num=min(w,28)*min(h,27)+Q(min(3,max(w-32,0))*min(h,54),2)
            else:
                num=min(w,31)*min(h,27)+min(w,3)*min(max(h-27,0),27)
            assert v==(ceil(Q(num*core.S,lcm(m,P))) if m!=576 else 0)
            stats["pure fees"]+=1
    for h in (14,32,41):
        for m,v in check.prev.pure(h).items():
            w=256//gcd(m,256)
            y=243//gcd(m,243)
            assert v==ceil(Q(min(w,47)*min(y,h)*core.S,lcm(m,P)))
            stats["pure fees"]+=1


def run():
    check.install()
    prior.check=check
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    grid()
    pending={"3XL01L9"}|{"3XL01S"+str(n) for n in range(0,8,2)}
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        addresses(tag,code)
        adjustment(cert,tag[5])
        pending.remove(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            if z==3:continue
            stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            if not z and l>=3 and u%4==1:
                w,fixed,(region,depths,job)=check.request(key,code,check.cut)
                assert w==88 and fixed==(10,30,40,60,100,150,250)
                assert not depths and order[-1]==70
                stats["clipped"]+=1
    assert not pending
    print("cases",len(expected),"tests",sum(n for k,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_,v in rows]
        assert all(int(b)+int(c)==int(v) for k,n,b,c,v in rows)
        margin=min(int(v) for k,n,*_,v in rows)
        print(mode,margin)
        assert margin>0
    print("PASS")


if __name__=="__main__":run()
