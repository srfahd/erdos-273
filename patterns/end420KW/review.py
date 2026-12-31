"""Integrate the ternary endpoint and the disjoint unions independently."""
from collections import Counter
from math import lcm
import sys
if not __debug__:raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check
from row270 import sieve as R
from unionR1L import direct as union


def run(check=check):
    assert sys.argv[3:]==["--signed"]
    check.install()
    seen=set()
    stats=Counter()
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        for k,v in cert:
            if k[0]!="p" or k[1]>=2:continue
            _,z,l,u,d,e,f,order=k
            req=check.request(k,code,check.cut)
            mode,(zone,(job,flag,delta),extra)=req
            shape,caps,order,bands=job
            assert shape==((256>>l,)*81,5)
            stats["selected"]+=1
            if req in seen:continue
            seen.add(req)
            if zone==1:
                assert mode in (0,1,2)
                plain,plus=extra[1],extra[0]
                r=check.Q(200,1000-d)
                absorbed={0:None,1:396,2:378}[mode]
                target={0:None,1:198,2:126}[mode]
                endpoint=(0,6,4)[mode]*3**(R.J-3)
                short=tuple(n for n in order if n!=absorbed)
                events=[]
                for a in range(l,R.A+1):
                    width=2**(R.A-a-(a<R.A))
                    for b in range(1,R.J+1):
                        lo=0 if b==R.J else 3**(R.J-b-1)
                        hi=3**(R.J-b)
                        split=min(hi,max(lo,endpoint))
                        active={m:p[2:] for m,p in check.core.mixed.items()
                                if p[0]<=a and p[1]<=b and m not in (absorbed,target)}
                        i,j=int(b==1),min(a,4)-1
                        terms=plain[i][j],1-r-plus[i][j]
                        if split>lo:
                            before=active|{target:check.core.mixed[target][2:]}
                            events.append((width*(split-lo),before,*terms))
                        if split<hi:events.append((width*(hi-split),active,*terms))
                assert sum(n for n,*_ in events)*3*2**l==2**R.A*3**R.J
                literal=union.experiment(caps)(short,events)
                got=check.price(req)
                if absorbed:
                    assert got[absorbed]==0
                    literal[absorbed]=0
                assert set(got)==set(literal)
                for n,value in literal.items():
                    diff=got[n]-value
                    assert 0<=diff<=4,(tag,n,diff)
                    stats["largest difference"]=max(stats["largest difference"],diff)
                stats["mode "+str(mode)]+=len(got)
                continue
            assert mode=="T" and zone==0
            factor=lcm(*(x.denominator for line in bands for x in line))
            events=[]
            for a in range(l,R.A+1):
                width=2**(R.A-a-(a<R.A))
                for b in range(1,R.J+1):
                    lo=0 if b==R.J else 3**(R.J-b-1)
                    hi=3**(R.J-b)
                    split=min(hi,max(lo,8*3**(R.J-3)))
                    active={m:p[2:] for m,p in check.core.mixed.items() if p[0]<=a and p[1]<=b}
                    without={m:p for m,p in active.items() if m not in (70,280)}
                    if split>lo:events.append(((split-lo)*width*factor,active))
                    if split<hi:events.append(((hi-split)*width*factor,without))
                    discount=bands[int(b==1)][min(a,4)-1]
                    if discount:
                        events.append((-(hi-lo)*width*int(factor*discount),{m:p for m,p in active.items() if m%5}))
            assert sum(n for n,vals in events if n>0)*3*2**l==2**R.A*3**R.J*factor
            direct=R.experiment(caps,5,0)(order,events)
            got=check.price(req)
            assert set(got)==set(order) and len(order)==517
            for n in order:
                diff=got[n]-(direct.get(n,0)+factor-1)//factor
                assert 0<=diff<=1,(tag,k[:7],n,diff)
                stats["upward"]+=int(diff>0)
                stats["prices"]+=1
    print("tests",stats["selected"],"distinct",len(seen))
    print("prices",stats["prices"],"one unit upward",stats["upward"])
    print("integration",sorted(stats.items()))
    print("PASS")


if __name__=="__main__":run()
