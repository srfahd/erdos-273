"""Literal integration across both shortened intervals for common F and 270 in the first region."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import lcm, prod
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m
from row270 import sieve as R
from group420 import bundle


@cache
def direct(z,lifts,job):
    shape,caps,order,bands=job
    group=(70,210)
    if z:
        order=group+tuple(i for i in order if i not in group)
    ordinary=[]
    grouped=[]
    # Magnify all multiplicities by the common denominator of the reference
    # routines. This cancels their divisions, so each integral remains exact.
    den=bundle.area*prod(p**e*(1000-x) for p,e,x in zip(bundle.P,bundle.depth,caps))
    factor=den*120*lcm(*(v.denominator for line in bands for v in line))
    for (a,b),(n,_) in R.histogram(shape,R.A,R.J).items():
        assert b>=1
        active={i:p[2:] for i,p in m.core.mixed.items() if p[0]<=a and p[1]<=b}
        assert active[70]==active[210]==(1,1,0)
        # One ninth is omitted only in R0. For rank one measure the part
        # of [1/9,1/3] inside [0,8/27]. All higher ranks lie inside.
        end=Q(8,27) if not z else Q(1,3)
        lower,upper=Q(1,3**(b+1)),Q(1,3**b)
        share3=(min(upper,end)-lower)/(upper-lower)
        assert 0<share3<=1
        # The surviving part of rank one of 5 for the block. The ordinary
        # suppression rule is used if no lift reduction was requested.
        end5=Q(25-lifts,125)
        share5=(end5-Q(1,25))/(Q(1,5)-Q(1,25))
        assert 0<share5<=1
        discount=bands[int(b==1)][min(a,4)-1]
        for depth,share in ((0,1-share3),(1,share3*share5),(2,share3*(1-share5))):
            if not share:continue
            entries=active.copy()
            for i in group[:1+z]:
                if not depth:del entries[i]
                else:entries[i]=(depth,1,0)
            target=grouped if z and depth==1 else ordinary
            size=Q(n*factor)*share
            assert (size/den).denominator==1
            target.append((int(size),entries))
            if discount:
                assert (size*discount/den).denominator==1
                target.append((-int(size*discount),{i:p for i,p in entries.items() if p[0]==0}))
    left=R.experiment(caps,5,0)(order,ordinary)
    right=bundle.experiment(caps,group)(order,grouped) if z else dict.fromkeys(order,0)
    actual=m.price((z,lifts,job))
    diff=Counter()
    for i in order:
        top=left[i]+right[i]
        assert top>=0
        delta=actual[i]-(top+factor-1)//factor
        assert delta in (0,1),(z,lifts,caps,i,delta)
        diff[delta]+=1
    return diff


def run():
    assert sys.argv[3:]==["--signed"]
    m.install()
    results=Counter()
    kinds=Counter()
    for tag,cert in m.weights().items():
        code=m.code_for(tag)
        for key,v in cert:
            if key[0]!='p' or key[1]>=2:continue
            _,z,l,u,d,e,f,_=key
            mode,r,job=m.request(key,code,m.cut)
            assert mode==z and l>=2
            rho=int(m.allowed(250,0,code,None,m.cut))
            assert rho+int(m.allowed(250,1,code,None,m.cut))==1
            base=200+8*rho*(not(z==0 and u%2 and tag[1] in "CS"))+240*(z==0)+(40+200*(z==0))*(u%2)
            assert r==(5*(1-z+u%2)+int(tag[1]=="N") if d<=base else 0)
            assert not z or 7*(1000-e)>=2000
            results.update(direct(z,r,job))
            kinds[z,r]+=1
    print("region and lift reduction",sorted(kinds.items()))
    print("distinct requests",direct.cache_info().currsize)
    print("tests",sum(kinds.values()),"prices",sum(results.values()))
    print("rounded excess",sorted(results.items()))
    print("PASS")


if __name__=="__main__":
    run()
