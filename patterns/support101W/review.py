"""Recompute the signed masks using raw integer numerators on the free grid."""
from collections import defaultdict
from math import gcd,isqrt
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Assertions required')
if __package__:
    from . import check
else:
    import check
from gridDV.grid import live

def main():
    assert sys.argv[3:]==['--signed']
    note,update=map(Path,sys.argv[1:3])
    core=check.core
    core.tables(note)
    bounds=core.revised(note,update)
    check.install()
    transcript=(check.here/'signed.txt').read_text().splitlines()
    def readrow(line):
        k,s,d,*r=line.split()
        return k,int(s),int(d),set(map(int,r))
    reported={int(n):(v,d,r) for n,v,d,r in map(readrow,transcript[47:-1])}
    partial={(q,n):(d,r) for q,n,d,r in map(readrow,transcript[9:45])}
    floors={}
    images=defaultdict(set)
    count=0
    for tag,cert in check.weights().items():
        code=check.code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=='p']
        jobs={r:check.m.prev.price(r) for r in {core.request(k,code,check.cut) for k,v in keys}}
        def report(prices,w,g):
            nonlocal count
            scale=core.S*g.denominator
            gap=g.numerator*core.S
            for n,f in prices.items():
                if tag[-1]=='9':
                    if n in check.skip:continue
                elif n!=352:continue
                count+=1
                div=gcd(144,n)
                top=max(f[x] for x in range(div) if core.allowed(n,x,code,None,check.cut))
                rhs=gap+top*g.denominator
                floors[tag,n]=rhs*10**15//(w*scale)
                if tag[-1]!='9':continue
                live_images={v%div for v in live
                             if core.allowed(n,v%div,code,None,check.cut)
                             and g.denominator*f[v%div]>=rhs}
                images[n].update(live_images)
                if (tag,n) in partial:
                    d,r=partial[tag,n]
                    assert live_images=={x for x in range(div) if x%d in r}
        core.check(code,check.cut,None,cert,bounds,jobs,report=report)
    for n in images:
        if n==352:
            key=('L309',352)
            floors[key]=max(floors[key],min(floors[t,n] for t in ('L300','L302','L304')))
        lo=min(floors[t,n] for t in ('L009','L029','L109','L309'))
        assert (lo>0)==(n in reported)
        if lo<=0:continue
        assert all((n+1)%k for k in range(2,isqrt(n+1)+1))
        v,d,r=reported[n]
        div=gcd(n,144)
        assert v==lo and div%d==0 and images[n]=={x for x in range(div) if x%d in r}
        assert all(len({x%k for x in images[n]})*div!=k*len(images[n])
                   for k in range(1,d) if div%k==0)
    print("absence tests",count,"unmarked labels",len(images))
    print("tagged supports",len(partial),"compulsory",len(reported))
    print("PASS")


if __name__=='__main__':main()
