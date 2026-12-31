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
            left=[t for t in range(u,8,2**(l-1)) if tag[0]=="G" or t!=int(tag[2])]
            clipping=not left and u==1
            assert mode==(5 if clipping else l if len(left)<2**(4-l) else 0)
            stats["selected"]+=1
            if req in seen:continue
            seen.add(req)
            if clipping:
                fixed=(10,30,40,100,150,240,250,270)
                order=fixed+tuple(m for m in order if m not in fixed and m!=70)+(70,)
                assert set(order)==set(job[2])
                assert sum(1000//5**check.core.mixed[m][2] for m in fixed[:-1])==888
            factor=160*lcm(*(x.denominator for line in bands for x in line))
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
                    without={m:p for m,p in active.items() if m!=70}
                    if clipping:
                        assert inside==0
                        for depth,n in ((1,112-40),(2,200-112)):
                            row={m:(p if m in fixed else (max(depth,p[0]),*p[1:]))
                                 for m,p in without.items()}
                            events.append((width*height*n*(factor//160),row))
                        continue
                    size=inside*short
                    if size:events.append((size*factor,active))
                    if size<width*height:events.append(((width*height-size)*factor,without))
                    discount=bands[int(b==1)][min(a,4)-1]
                    if discount:
                        events.append((-height*width*int(factor*discount),{m:p for m,p in active.items() if m%5}))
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
