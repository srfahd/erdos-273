"""Check the nine comparisons independently on the normalized CRT grid."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd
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
    h,u,q,i=map(int,(tag[0],tag[3],tag[4],tag[5]))
    binary={10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2),70:(2,0),
            88:(8,2*h),100:(4,2),112:(16,2*u),240:(2,0),250:(2,0),
            280:(4,0) if q==9 else (8,2*q)}
    zones={n:{0} for n in (30,60,150)}
    zones.update({n:{4} for n in (42,66,126,210,330,378,462)})
    zones[198]={0,3,5}
    zones[270]={3,5}
    if i<8:
        zones[336]={4}
        binary[336]=(16,2*i)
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
                 and x%d in S and (n!=420 or x%12 in (0,4,10))
                 and (n!=336 or i!=8 or x%12!=4)}
        assert desired and desired=={x for x in range(g) if check.allowed(n,x,code,None,check.cut)}
        stats['addresses']+=g


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=parity.counts(z,t,j,tag[:4])
    assert not s
    q,i=map(int,tag[-2:])
    if i<8 and z and (2*t-2*i)%gcd(32,336)==0:b+=1
    assert b<=5
    p=int(q!=9 and (2*t-2*q)%gcd(32,280)==0)
    args=(a-8,min(b,4),c,omit,p)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


@cache
def direct(z,caps,entry):
    a,b,c,omit,p=entry
    if not z and not p:
        result=parity.direct(z,caps,(a+8,b,c,0,omit))
    else:
        assert not omit
        H,T,P=coefficients(z,caps,a+8,b,c,p,z)
        result=H,dict(zip(octets.bits,T)),P,0
    x,W,y,h=result
    assert check.cell(z,caps,*entry)==(x,tuple(W[k] for k in octets.bits),y,h)
    return result


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.direct=direct
    pending=set(product(("0XL0","1XL0","3XL0","0XL2"),(0,2),(0,4,5,10,11),range(0,8,2)))
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        addresses(tag,code)
        q,i=map(int,tag[-2:])
        active={x for x in pending if x[0]==tag[:4] and q in (9,x[1]) and
                (i==9 or (i==8 and x[2]!=4) or (i==x[3] and x[2]==4))}
        assert active
        pending-=active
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
        assert expected==[(k,int(n)) for k,n,v in rows]
        margin=min(int(v) for k,n,v in rows)
        print(mode,margin)
        assert margin>0
    print("PASS")


if __name__=="__main__":run()
