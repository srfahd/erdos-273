"""Reconstruct the physical cells, projected addresses and active prefixes."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from mark400DKX import audit as previous
base=previous.base
stats=previous.stats


def run():
    check.install()
    base.prior.check=check.m
    # Compare against the direct low-prime expressions.
    from types import SimpleNamespace
    prior=base.prior.parity.check
    def in_region_zero(z,caps,a,b,c,s,omit,large):
        assert z==0 and s==0 and large
        return check.cell(0,caps,a,b,c,omit)
    base.prior.parity.check=SimpleNamespace(
        cell=in_region_zero,code_for=prior.code_for,position=prior.position)
    octets=base.octets
    octets.geometry=base.digits.previous.geometry
    octets.check=check.t
    octets.direct=base.prior.direct
    left={tag+str(i) for tag in check.m.orig if tag[0]=="3" for i in range(8)}
    left.difference_update(check.m.cases)
    assert len(left)==24
    expected=[]
    for tag,cert in check.weights():
        left.remove(tag)
        code=check.code_for(tag)
        previous.addresses(tag,code)
        octets.counts=lambda z,t,j,slot:previous.counts(z,t,j,tag)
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
                    a,_,_,omit=previous.counts(z,t,j,tag)
                    assert a+8==888 and omit
            stats["prefix "+str(single)]+=1
    assert left=={"3XL017"+r+e for r in "246" for e in "15"}
    print("cases",len(expected),"tests",sum(n for _,n in expected),"remaining"," ".join(sorted(left)))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in rows)
        print(mode,min((int(v),k) for k,n,b,c,v in rows))
    print("PASS")


if __name__=="__main__":run()
