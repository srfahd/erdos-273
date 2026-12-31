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
addresses,direct=prior.addresses,prior.direct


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
    if tag[6]=="I" and (v-6)%gcd(864,352)==0:c+=1
    if (v-28)%gcd(864,378)==0:b+=1
    assert b<=5 and c<=6
    args=(a-8,b,c,omit)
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
            for r in (4,6,10):
                mode={0:"D",4:"E",6:"R",10:"F",11:"A"}[r]
                for slot in ("NI" if q+h=="31" and r==10 else "U"):
                    for u in ("012" if mode in "EF" else "0"):
                        pending.add(q+"XL"+i+h+mode+slot+u)
    assert len(pending)==45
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
