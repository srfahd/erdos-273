"""Transport the initial addresses and verify all 672 cases by congruences."""
from itertools import product
from functools import cache
from math import gcd
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from mark400DKX import audit as previous
base=previous.base
stats=previous.stats


def transport():
    e=check.prev
    parents=[k+str(i) for k in e.orig for i in range(8)
             if k[0]=="0" and k+str(i) not in e.cases]
    assert len(parents)==24
    seen=set()
    for tag in parents:
        i,h,s,r,u=map(int,tag[3:8])
        flip={1} if u==5 else set()
        if i==0 and r==6:flip.add(2)
        if i==2 and s==4:flip.add(0)
        t=[x^4 if x%4 in flip else x for x in range(16)]
        assert sorted(t)==list(range(16))
        assert all(t[x%d]%d==t[x]%d for x in t for d in (1,2,4,8))
        assert t[3]==3 and t[i]==i
        head=f"0XL{i}{h}{t[s]}{t[r]}{t[u]}"
        assert head in check.heads
        a,b=e.code_for(tag),e.code_for(head)
        lift=[(x+72)%144 if x%2==0 and x//2%4 in flip else x for x in range(144)]
        assert sorted(lift)==list(range(144))
        assert all(y%9==x%9 and (x==y if x%2 else y%16==2*(t[x//2%8]%8))
                   for x,y in enumerate(lift))
        for n in set(e.core.mixed)|set(e.core.domain(e.cut)[0][1]):
            g=gcd(144,n)
            for x in range(g):
                assert e.allowed(n,x,a,None,e.cut)==e.allowed(n,lift[x]%g,b,None,e.cut),(tag,n,x)
            stats["transport addresses"]+=g
        for j in range(16):
            raw=t[j]
            suffix=raw if i==2 and t[u]==1 else 99
            k=head+f"{suffix:02d}"
            code=check.code_for(k)
            x=next(x for x in range(2*j,96,32) if x%6==4)
            assert check.allowed(672,lift[x]%48,code,None,e.cut)
            seen.add(k)
            stats["transports"]+=1
    assert seen==set(check.cases) and len(seen)==39


@cache
def counts(z,t,j,tag):
    a,b,c,omit=previous.counts(z,t,j,tag[:8])
    idx=int(tag[8:])
    if idx<16:
        x=next(x for x in range(2*t,864,32) if x%27==3*j+z)
        r=next(r for r in range(2*idx,96,32) if r%6==4)
        b=min(5,b+int((x-r)%gcd(672,864)==0))
    result=a,b,c,omit
    assert result==check.position(z,t,j,0,check.code_for(tag)[14:])
    return result


def run():
    check.install()
    transport()
    base.prior.check=check
    octets=base.octets
    octets.geometry=base.digits.previous.geometry
    octets.check=check.t
    octets.direct=base.prior.direct
    expected=[]
    for tag,cert in check.weights():
        code=check.code_for(tag)
        parent=check.prev.code_for(tag[:8])
        idx=int(tag[8:])
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            g=gcd(n,144)
            for x in range(g):
                ok=check.prev.allowed(n,x,parent,None,check.cut)
                if n==672 and idx<16:ok=ok and (x-2*idx)%16==0
                assert ok==check.allowed(n,x,code,None,check.cut)
            stats["addresses"]+=g
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        for key in keys:
            _,z,l,u,d,e,f,order=key
            stats["cells"]+=octets.compare(z,l,u,(d,e,f),code)
            if z:continue
            w,fixed,(region,depths,job)=check.request(key,code,check.cut)
            if l>=3 and u%4==1:single=40
            elif l==4 and u==3:single=240
            else:
                assert not w
                continue
            assert w==88 and fixed==(10,30,single,60,100,150,250)
            stats["prefix "+str(single)]+=1
    print("cases",len(expected),"tests",sum(n for _,n in expected))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in rows)
        print(mode,min((int(v),k) for k,n,b,c,v in rows))
    print("PASS")


if __name__=="__main__":run()
