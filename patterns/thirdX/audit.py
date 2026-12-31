"""Check normalized positions, individual counts at 7 and 11 and the intersection credit."""
from fractions import Fraction as Q
from collections import Counter
from functools import cache
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from small280V import audit as parity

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
        if n==180:
            addr={"D":{0},"A":{11},"R":{6},"E":{4},"F":{10},"C":{4,5,6,10,11}}
            desired={x for x in desired if x%12 in addr[tag[5]]}
        if n==352 and tag[6]=="N":desired={v for v in desired if v%8!=6}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,check.cut)},(tag,n,desired)
        stats['addresses']+=g


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=parity.counts(z,t,j,tag[:4])
    assert not s
    h,y=int(tag[4]),0
    v=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    r=next(k for k in range(0,18,2) if (k-1-3*y)%9==0)
    c+=int((v-r)%gcd(198,864)==0)
    r=next(k for k in range(2*h,36,4) if (k-1-3*y)%9==0)
    c+=int((v-r)%gcd(396,864)==0)
    if tag[5] in "DEF":
        res=next(w for w in range(36) if w%4==2*(tag[5]=="F") and
                 w%9==3*int(tag[-1])+(tag[5]!="D"))
        if (v-res)%gcd(864,180)==0:a+=200
    if tag[6]=="I" and (v-6)%gcd(864,352)==0:c+=1
    if (v-28)%gcd(864,378)==0:b+=1
    assert b<=5 and c<=6
    args=(a-8,b,c,omit)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


@cache
def coefficients(z,caps,a,b,c,p,rectangle):
    d,e,f=caps
    v,x,y=(Q(1000,prime*(1000-cap)) for prime,cap in zip((5,7,11),caps))
    assert 0<max(v,x,y)<1 and a<=648
    U=min(Q(1),Q(1000-a,1000-d))
    assert U>=v and (not z or 2*x<=1)
    def seven(i):return min(Q(1),x*(7-b-i))
    def eleven(i):return min(Q(1),y*(11-c-i))
    V,W=seven(0),eleven(0)
    common=min(1+z,6-b)
    assert b+common<=6 and c+z<=10
    changes=[V-seven(common)]+[V-seven(1)]*min(p,6-b-common)
    D=sum(changes)
    F=W-eleven(z)
    lengths=[max(v/5,min(v,Q(a+200+160*j-d,1000-d))) for j in range(len(changes))]
    assert lengths==sorted(lengths) and V-D>=x and W-F>=y
    assert D<=V-seven(common+len(changes)-1)
    k0=kE=kL=cross=Q()
    if rectangle:
        assert z==1
        def penalty(i,j):
            missing7=max(0,Q(7*e,1000)-b-i)
            missing11=max(0,Q(11*f,1000)-c-j)
            return x*y*max(0,1-missing7-missing11)
        k0=penalty(0,0)
        kL=penalty(0,1)-k0
        remaining=(V-D)*(W-F)-k0-kL
        cross=min(D*F,remaining)
        kE=min(penalty(common,0)-k0,remaining-cross)
        assert min(k0,kL,cross,kE)>=0 and kE+cross<=remaining
        assert k0+kL+kE<=penalty(common,1)
    def nested(X,Y,Z):
        # The shorter events are placed inside the longer ones.
        value=(X-v)*Y*Z
        wall=v
        for width,dec in reversed(list(zip(lengths,changes))):
            value+=(wall-width)*Y*(Z-F)
            Y-=dec
            wall=width
        value+=wall*Y*(Z-F)
        loss=k0*X+kE*lengths[0]+kL*v
        if D:loss+=sum(width*dec*cross/D for width,dec in zip(lengths,changes))
        return max(Q(),value-loss)
    def high(i,j,k):
        X,Y,Z=U-v,V-x,W-y
        if not (i or j or k):
            return nested(X,Y,Z)/((1-v)*(1-x)*(1-y))
        if not (j or k):
            return max(Q(),Y*Z-k0)/((1-x)*(1-y))
        A,B,C=(1 if i else X),(1 if j else Y),(1 if k else Z)
        if not (i or j):
            A=A*B-sum(w*h for w,h in zip(lengths,changes))
            B=1
        if not (i or k):
            A=A*C-v*F
            C=1
        return max(Q(),A*B*C)/(1 if i else 1-v)/(1 if j else 1-x)/(1 if k else 1-y)
    return 1-U,tuple(high(*t) for t in octets.bits),nested(U,V,W)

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


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    pending=set()
    for q,i in ("00","02","30"):
        for h in "01":
            for r in (0,4,6,10,11):
                mode={0:"D",4:"E",6:"R",10:"F",11:"A"}[r]
                if (q+i+h) in ("000","300") and r!=0:mode="C"
                for slot in ("NI" if q+h=="31" and r in (0,11) else "U"):
                    for u in ("012" if mode in "EF" else "0"):
                        pending.add(q+"XL"+i+h+mode+slot+u)
    assert len(pending)==42
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        addresses(tag,code)
        pending.remove(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        for key in keys:
            _,z,l,u,d,e,f,order=key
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
