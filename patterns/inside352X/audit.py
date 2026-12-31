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
from thirdX.audit import coefficients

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
    if tag[7]!="9":binary[336]=(16,2*int(tag[7]))
    if tag[8]!="9":binary[280]=(8,2*int(tag[8]))
    binary[352]=(8,2) if tag[6]=="O" else (4,0) if tag[6]=="E" else (
                  (2,1) if tag[6]=="S" else (1,0))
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
        if n==352 and tag[6]=="N":desired={v for v in desired if v%8!=0}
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
    if tag[5] in "DEF":
        res=next(w for w in range(36) if w%4==2*(tag[5]=="F") and
                 w%9==3*int(tag[-1])+(tag[5]!="D"))
        if (v-res)%gcd(864,180)==0:a+=200
    if (v-28)%gcd(864,378)==0:b+=1
    if tag[7]!="9":
        r=next(k for k in range(2*int(tag[7]),48,16) if k%3==1)
        if (v-r)%gcd(864,336)==0:b+=1
    p=int(tag[8]!="9" and (v-2*int(tag[8]))%gcd(864,280)==0)
    assert b<=6 and c<=5 and not (p and omit)
    args=(a-8,min(4,b),c,omit,p)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


@cache
def direct(z,caps,entry):
    a,b,c,omit,p=entry
    if not z and p:
        assert not omit and a+8==448
        H,T,P=coefficients(z,caps,a+8,b,c,p,0)
        result=H,dict(zip(octets.bits,T)),P,Q()
    elif not z:
        result=parity.direct(z,caps,(a+8,b,c,0,omit))
    else:
        assert not omit
        H,T,P=coefficients(z,caps,a+8,b,c,p,1)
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
        for r in (0,4,6,10,11):
            for dest in range(8):
                if dest==2*int(q):continue
                slot="N" if q=="0" else "S" if dest%2 else "E" if dest%4==0 else "O"
                mode="D" if not r else ("C" if slot!="S" else {4:"E",6:"R",10:"F",11:"A"}[r])
                head=q+"XL"+i+"1"+mode+slot
                for j in ("0246" if head=="0XL21CN" or mode=="A" else "9"):
                    for k in ("02" if mode=="A" and j!="0" else "9"):
                        for u in ("012" if mode in "EF" else "0"):
                            pending.add(head+j+k+u)
    assert len(pending)==26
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
