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
from thirdX import audit as prior
stats=prior.stats

@cache
def direct(z,caps,entry):
    a,b,c,omit,remove=entry
    if not remove:
        ans=prior.direct(z,caps,entry[:-1])
    elif z:
        ans=prior.direct(z,caps,(a-8,b,c,omit))
    else:
        ans=parity.direct(z,caps,(a,b,c,0,omit))
    H,T,P,S=ans
    assert check.cell(z,caps,*entry)==(H,tuple(T[k] for k in octets.bits),P,S)
    return ans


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
        if n==240:
            desired={v for v in desired if v%6==0}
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
    if tag[5]=="D" and v%36==0:a+=200
    if tag[:5]=="3XL01" and (v-6)%gcd(864,352)==0:c+=1
    if (v-28)%gcd(864,378)==0:b+=1
    assert b<=5 and c<=6
    args=(a-8,b,c,omit,z==int(tag[-1]))
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    pending=set()
    for q,i in ("00","02","30"):
        for h in "01":
            for r in (0,11):
                tag=q+"XL"+i+h+("D" if not r else "A")
                pending.update((tag+"0",tag+"1"))
    assert len(pending)==24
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
            remove,req=check.request(key,code,check.cut)
            assert remove==(z==int(tag[-1]))
            if remove:
                tail=[70] if not z and l>1 and u%2 else []
                assert order[-1-len(tail):]==[250]+tail
            if not z and l>=3 and u%4==1:
                w,fixed,(region,depths,job)=req
                assert w==88-8*remove
                assert fixed==(10,30,40,60,100,150)+(250,)*(not remove)
                assert not depths and order[-1]==70
                stats["clipped"]+=1
    assert not pending
    print("cases",len(expected),"tests",sum(n for k,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        margin=[]
        for (tag,cert),(k,n,b,c,v,L,U) in zip(check.weights(),rows,strict=True):
            assert k==tag and int(b)+int(c)==int(v)>0
            margin.append(int(v))
            keys=[(key,w) for key,w in cert if key[0]=="p"]
            weight=sum(w for key,w in keys)
            for M,bound in ((6000,L),(18000,U)):
                rates=Counter()
                target=0 if tag[-1]=="0" else 4
                # One arbitrary residue at 250 fixes all the 5-coordinates.
                for x in range(0,M,250):
                    if x%6!=target:continue
                    for (_,z,l,u,d,e,f,order),w in keys:
                        if z==int(tag[-1]) and x%(2**l)==2*u:
                            rates[x]+=Q(w*1000,(1000-d)*weight*M)
                assert len(rates)==M//750
                largest=sorted(rates.values(),reverse=True)
                m=int(bound)
                assert sum(largest[:m-1])<Q(int(v),10**15)<=sum(largest[:m])
                if tag[-1]=="1":
                    assert m>=(2 if M==6000 else 4)
                elif tag[5]=="A":
                    assert m>=(7 if M==6000 else 19)
                else:
                    assert m>=(6 if M==6000 else 17)
        print(mode,min(margin))
    print("PASS")


if __name__=="__main__":run()
