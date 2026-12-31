"""Check all address projections, marked cells and the exhaustive case split."""
from math import gcd
from functools import cache
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from batchDKX import audit as previous
base=previous.base
stats=previous.stats


@cache
def counts(z,t,j,tag):
    a,b,c,omit=previous.counts(z,t,j,tag[:7])
    if (2*t-2*int(tag[-1]))%16==0 and (z or 2*t%4==0):
        a+=40
    result=a,b,c,omit
    assert result==check.position(z,t,j,0,check.code_for(tag)[14:])
    return result


def addresses(tag,code):
    par=check.prior.code_for(tag[:7])
    for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
        d=gcd(n,144)
        R={x for x in range(d) if check.prior.allowed(n,x,par,None,check.cut)}
        if n in check.support:
            divisor,S=check.support[n]
            R={x for x in R if x%divisor in S}
        if n==400:R&={2*int(tag[-1])}
        assert R and R=={x for x in range(d) if check.allowed(n,x,code,None,check.cut)}
        stats["addresses"]+=d


def run():
    check.install()
    base.prior.check=check
    # Compare the direct formulas at 5 to the extended lengths used here.
    from types import SimpleNamespace
    def in_region_zero(z,caps,a,b,c,s,omit,large):
        assert z==0 and s==0 and large
        return check.cell(0,caps,a,b,c,omit)
    base.prior.parity.check=SimpleNamespace(
        cell=in_region_zero,code_for=base.prior.parity.check.code_for,
        position=base.prior.parity.check.position)
    octets=base.octets
    octets.geometry=base.digits.previous.geometry
    octets.check=check.t
    octets.direct=base.prior.direct
    left={tag+str(i) for tag in check.orig for i in range(8)}
    expected=[]
    for tag,cert in check.weights():
        left.remove(tag)
        code=check.code_for(tag)
        addresses(tag,code)
        octets.counts=lambda z,t,j,slot:counts(z,t,j,tag)
        keys=[key for key,w in cert if key[0]=="p"]
        expected.append((tag,len(keys)))
        for key in keys:
            _,z,l,u,d,e,f,order=key
            caps=d,e,f
            stats["cells"]+=octets.compare(z,l,u,caps,code)
            if z:continue
            w,fixed,(region,depths,job)=check.request(key,code,check.cut)
            assert region==0 and bool(depths)==(u%2==0)
            if l>=3 and u%4==1:single=40
            elif l==4 and u==3:single=240
            else:
                assert not w
                continue
            assert w==88 and fixed==(10,30,single,60,100,150,250)
            for t in range(u,16,2**(l-1)):
                for j in range(9):
                    a,_,_,omit=counts(z,t,j,tag)
                    assert a+8==888 and omit
            stats["prefix "+str(single)]+=1
    wanted={k+i for k in ("0XL0042","0XL0046","0XL2006","0XL2046","0XL2106","0XL2146")
            for i in "1357"}
    wanted.update("3XL017"+r+str(i) for r in "246" for i in range(8))
    assert wanted==left
    print("cases",len(expected),"tests",sum(n for _,n in expected),"remaining",len(left))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in rows)
        print(mode,min((int(v),k) for k,n,b,c,v in rows))
    print("PASS")


if __name__=="__main__":run()
