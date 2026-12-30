"""Integrate the single and paired jobs over separate binary and 5-adic strips."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import lcm,prod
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
def direct(mode,lifts,job):
    shape,caps,order,bands=job
    group=(70,210)
    order=group+tuple(i for i in order if i not in group)
    ordinary=[]
    grouped=[]
    # Magnify all multiplicities by the common denominator of the reference
    # routines. This cancels their divisions, so each integral remains exact.
    den=bundle.area*prod(p**e*(1000-x) for p,e,x in zip(bundle.P,bundle.depth,caps))
    factor=den*20*lcm(*(v.denominator for line in bands for v in line))
    for (a,b),(n,_) in R.histogram(shape,R.A,R.J).items():
        assert b>=1
        active={i:p[2:] for i,p in m.core.mixed.items() if p[0]<=a and p[1]<=b}
        assert active[70]==active[210]==(1,1,0)
        # Intersect 210 with the retained binary interval. If the
        # test is a half, retain the first half of that interval.
        if mode==3 or a==2:del active[210]
        # The surviving part of rank one of 5 for the block. The ordinary
        # suppression rule is used if no lift reduction was requested.
        end5=Q(25-lifts,125)
        share5=(end5-Q(1,25))/(Q(1,5)-Q(1,25))
        assert 0<share5<=1
        discount=bands[int(b==1)][min(a,4)-1]
        for depth,share in ((1,share5),(2,1-share5)):
            if not share:continue
            entries=active.copy()
            for i in group:
                if i not in active:continue
                entries[i]=(depth,1,0)
            target=grouped if 210 in active and depth==1 else ordinary
            size=Q(n*factor)*share
            assert (size/den).denominator==1
            target.append((int(size),entries))
            if discount:
                assert (size*discount/den).denominator==1
                target.append((-int(size*discount),{i:p for i,p in entries.items() if p[0]==0}))
    left=R.experiment(caps,5,0)(order,ordinary)
    right=bundle.experiment(caps,group)(order,grouped)
    actual=(m.partial if mode==2 else m.single)((0,(1,lifts,job)))
    diff=Counter()
    for i in order:
        top=left[i]+right[i]
        assert top>=0
        delta=actual[i]-(top+factor-1)//factor
        assert delta in (0,1),(mode,lifts,caps,i,delta)
        diff[delta]+=1
    return diff



if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    requests=set()
    counts=Counter()
    for model in (m.left,m.right):
        model.install()
        for tag,cert in model.weights().items():
            code=model.code_for(tag)
            for k,v in cert:
                if k[0]!="p" or k[1]!=1:continue
                _,z,l,u,d,e,f,order=k
                for qq in range(4):
                    mode,(w,(zone,r,job))=m.request(k,code,model.cut,qq)
                    keep={t for t in range(8) if (t-u)%2**(l-1)==0}
                    leftover={t for t in keep if t%4!=qq}
                    assert mode==(0 if keep==leftover else 2 if leftover else 3)
                    if not mode:continue
                    assert not w and zone==1
                    assert r==(1+5*(u%2) if d<=208+40*(u%2) else 0)
                    assert 7*(1000-e)>=2000
                    if mode==2:assert 2*len(leftover)==len(keep)
                    requests.add((mode,r,job))
                    counts[mode]+=1
    print("affected tests",sorted(counts.items()))
    print("distinct requests",len(requests))
    totals=Counter()
    for req in requests:totals.update(direct(*req))
    print("price excess",sorted(totals.items()))
    print("PASS")
