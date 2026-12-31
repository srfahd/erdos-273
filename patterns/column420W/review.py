"""Literal integration at the binary and ternary support endpoints of 70."""
from collections import Counter
from math import lcm
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from row270 import sieve as R


def run():
    assert sys.argv[3:]==["--signed"]
    check.install()
    seen=set()
    stats=Counter()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,v in cert:
            if k[:2]!=["p",0]:continue
            _,z,l,u,d,e,f,order=k
            req=check.request(k,code,check.cut)
            mode,(zone,(job,flag,delta),extra)=req
            shape,caps,order,bands=job
            assert not zone and shape==((256>>l,)*81,5) and not flag and not delta and extra is None
            left=[t for t in range(u,8,2**(l-1)) if tag=='31' or t%2]
            assert mode==('T' if tag=='31' else 3 if not left else 2 if l==1 else 0)
            stats["selected"]+=1
            if req in seen:continue
            seen.add(req)
            if not left:order=tuple(n for n in order if n!=70)+(70,)
            factor=lcm(*(x.denominator for line in bands for x in line))
            events=[]
            for a in range(l,R.A+1):
                lower=0 if a==R.A else 2**(R.A-a-1)
                upper=2**(R.A-a)
                width=upper-lower
                inside=max(0,min(upper,len(left)*2**(R.A-4))-lower)
                for b in range(1,R.J+1):
                    lo=0 if b==R.J else 3**(R.J-b-1)
                    hi=3**(R.J-b)
                    height=hi-lo
                    short=max(0,min(hi,8*3**(R.J-3))-lo)
                    active={m:p[2:] for m,p in check.core.mixed.items() if p[0]<=a and p[1]<=b}
                    if tag=='30' and 420 in active:
                        assert active[420]==(1,1,0)
                        active[420]=(0,1,0)
                    without={m:p for m,p in active.items() if m!=70}
                    size=inside*short
                    if size:events.append((size*factor,active))
                    if size<width*height:events.append(((width*height-size)*factor,without))
                    discount=bands[int(b==1)][min(a,4)-1]
                    if discount:
                        events.append((-height*width*int(factor*discount),{m:p for m,p in active.items() if p[0]==0}))
            assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*factor
            direct=R.experiment(caps,5,0)(order,events)
            got=check.price(req)
            assert set(got)==set(order) and len(order)==517
            for n in order:
                diff=got[n]-(direct.get(n,0)+factor-1)//factor
                assert 0<=diff<=1,(tag,k[:7],n,diff)
                stats["prices"]+=1
                stats["rounding"]+=diff
    print("tests",stats["selected"],"distinct",len(seen))
    print("prices",stats["prices"],"one unit upward",stats["rounding"])
    print("PASS")


if __name__=="__main__":run()
