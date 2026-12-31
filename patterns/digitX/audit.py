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
    a,b,c,omit,s=entry
    if not s:return prior.direct(z,caps,entry[:-1])
    if a<800 or omit:return parity.direct(z,caps,(a+8,b,c,s,omit))
    assert not z and a==800 and s==40 and not omit
    d,e,f=caps
    v=Q(200,1000-d)
    def V(k):return min(Q(1),Q((7-k)*1000,7*(1000-e)))
    def W(k):return min(Q(1),Q((11-k)*1000,11*(1000-f)))
    selected=Q(1000-808,1000-d)
    assert 0<selected<v<1
    r=Q(1000,7*(1000-e))
    w=Q(1000,11*(1000-f))
    weights={(i,j,k):i*(1 if j else (V(b)-r)/(1-r))*(1 if k else (W(c)-w)/(1-w))
             for i,j,k in octets.bits}
    pure=selected*V(b+1)*W(c)
    credit=Q(848-808,1000-d)
    assert check.cell(z,caps,*entry)==(1-v,tuple(weights[x] for x in octets.bits),pure,credit)
    return 1-v,weights,pure,credit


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
            desired={v for v in desired if v%6==0 and (tag[6]=="9" or v%16==2*int(tag[6]))}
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
    active=set()
    if tag[5]=="D" and v%36==0:active.add(180)
    if tag[6]!="9":
        r=next(k for k in range(0,48,6) if k%16==2*int(tag[6]))
        if (v-r)%gcd(864,240)==0:
            active.add(240)
            a+=200
    if v%4==2:active.add(100)
    if v%6==0:active.add(150)
    if tag[-1]=="S":
        drop={240} if {180,240}<=active else set()
    else:
        marked=180 if tag[-1]=="P" else 240
        drop=active&{100,150} if marked in active else set()
    s=sum(1000//gcd(125,m) for m in drop)
    if (v-28)%gcd(864,378)==0:b+=1
    assert b<=5 and c<=6
    args=(a-8-s,b,c,omit,s)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


def run():
    check.install()
    prior.check=check
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    pending=set()
    for q,i in ("00","02","30"):
        for h in "01":
            for r in (0,11):
                tag=q+"XL"+i+h+("D" if not r else "A")
                if not r:pending.add(tag+"9P")
                for v in range(0,48,6):
                    if v%24==18:continue
                    address=tag+str(v%16//2)
                    pending.add(address+"F")
                    if not r and v%4==0:pending.add(address+"S")
    assert len(pending)==102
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
