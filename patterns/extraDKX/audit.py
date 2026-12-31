"""Reconstruct the physical cells, projected addresses and active prefixes."""
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from mark400DKX import audit as previous
base=previous.base
stats=previous.stats


from fractions import Fraction as Q
from functools import cache
from itertools import product


@cache
def intervals(a,b,c,d,e,f):
    """Integrate increments in the five comparison intervals for every subset."""
    v=Q(200,1000-d)
    W=v-min(Q(160,1000-d),max(0,Q(d-a,1000-d)))
    assert v/5<=W<=v and 7*(1000-e)>=2000
    def loss(q,p,length):
        return max(0,(1000*length-q)/(1000-q))
    def B(x):return loss(e,7,x)
    def C(x):return loss(f,11,x)
    b0,c0=Q(b,7),Q(c,11)
    rates=check.rates(a,b,c,d,e,f)
    for bits in product(range(2),repeat=5):
        h,i,j,k,l=bits
        gain=Q()
        edges=sorted({Q(),v/5,W,v})
        for left,right in zip(edges,edges[1:]):
            base=b0+Q(2,7)*(right<=W)
            more=Q(h+l,49)+Q(i*(right<=W)+k*(right<=v/5),7)
            gain+=(right-left)*C(c0)*(B(base+more)-B(base))
            gain+=(right-left)*B(b0)*(C(c0+Q(1+j,11))-C(c0+Q(1,11)))
        assert gain>=sum(x*y for x,y in zip(bits,rates))
        stats["interval subsets"]+=1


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
    from quarter400X import check as earlier
    left.difference_update(earlier.cases)
    assert len(left)==6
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
            if z==1:
                for t in range(u,16,2**(l-1)):
                    for j in range(9):
                        a,b,c,omit=previous.counts(z,t,j,tag)
                        assert not omit
                        intervals(a+8,b,c,d,e,f)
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
    assert not left
    print("cases",len(expected),"tests",sum(n for _,n in expected),"remaining",len(left))
    for k,n in sorted(stats.items()):print(k,n)
    for mode in ("fast","signed"):
        rows=[s.split() for s in (check.here/(mode+".txt")).read_text().splitlines()[1:]]
        assert expected==[(k,int(n)) for k,n,*_ in rows]
        assert all(sum(map(int,x))==int(v)>0 for k,n,*x,v in rows)
        print(mode,min((int(v),k) for k,n,*x,v in rows))
    print("PASS")


if __name__=="__main__":run()
