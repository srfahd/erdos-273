"""Audit 378 on ninth 1 of the large region of 42."""
from functools import cache
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from doubleX import audit as previous
octets,stats=previous.octets,previous.stats


@cache
def counts(z,t,j,tag):
    a,b,c,s,omit=previous.parity.counts(z,t,j,tag[:4])
    assert not s
    h,y,w=map(int,tag[4:7])
    assert y==w
    v=next(x for x in range(2*t,864,32) if x%27==3*j+z)
    r=next(k for k in range(0,18,2) if (k-1-3*y)%9==0)
    c+=int((v-r)%gcd(198,864)==0)
    r=next(k for k in range(2*h,36,4) if (k-1-3*w)%9==0)
    c+=int((v-r)%gcd(396,864)==0)
    if tag[-1]=="H" and v%gcd(864,180)==0:a+=200
    if (v-4)%gcd(864,378)==0:b+=1
    assert b<=4 and c<=5
    args=(a-8,b,c,omit)
    assert args==check.position(z,t,j,0,check.code_for(tag)[14:])
    return args


def run():
    check.install()
    previous.check=check
    octets.geometry=previous.previous.geometry
    octets.check=check.t
    octets.direct=previous.direct
    pending={q+"XL"+i+h+y+y+s for q,i in ("00","02","30") for h in "01"
             for y in "012" for s in ("HO" if (q,h,y)==("3","1","2") else "N")}
    assert len(pending)==19
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        previous.addresses(tag,code)
        pending.remove(tag)
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys),sum(k[1]==1 for k in keys)))
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        for key in keys:
            _,z,l,u,d,e,f,order=key
            stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            flag,(w,fixed,(region,depths,job))=check.request(key,code,check.cut)
            assert flag==(2 if z==1 else 0)
            if not z and l>=3 and u%4==1:
                assert w==88 and fixed==(10,30,40,60,100,150,250)
                assert not depths and order[-1]==70
                stats["clipped"]+=1
    assert not pending
    print("cases",len(expected),"tests",sum(n for k,n,p in expected),
          "combined",sum(p for k,n,p in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[line.split() for line in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n),int(p)) for k,n,p,b,c,v in rows]
        assert all(int(b)+int(c)==int(v) for k,n,p,b,c,v in rows)
        margin=min(int(v) for k,n,p,b,c,v in rows)
        print(mode,margin)
        assert margin>0
    print("PASS")


if __name__=="__main__":run()
