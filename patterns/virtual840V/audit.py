"""Recompute both margins with positive names 280,420 and explicit projections."""
from collections import Counter
from pathlib import Path
from math import gcd
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from even420V import check as t

def allowed(m,r,code,u,c):
    return m in (280,420) or t.allowed(m,r,code,u,c)


def compare(tag,cert):
    code=t.code_for(tag)
    keys=[(k,v) for k,v in cert if k[0]=="p"]
    req={t.request(k,code,t.cut) for k,v in keys}
    jobs={r:t.price(r) for r in req}
    # Binary and ternary tests touch each virtual class on the appropriate
    # congruence, before any deletion. Small region 3 has an extra whole
    # comparison, marked by u=3, with no change to the tested congruence.
    point=Counter()
    for k,v in keys:
        _,z,l,u,*rest=k
        assert z in (0,1,3,5) and l>=1
        if l==1:assert u==0 or (z,u)==(3,3)
        p=jobs[t.request(k,code,t.cut)]
        for x in range(24):
            if x%3+3*(x%2)!=z:continue
            if (x//2-u)%2**(min(l,3)-1):continue
            for m in (280,420):point[m,x]+=p[m]*v
    witness={}
    def report(rows,W,gap):
        assert W==sum(v for k,v in keys)
        for m in (280,420):
            g=gcd(144,m)
            for x in range(g):
                vals=[point[m,i] for i in range(x,24,g)]
                if m==420:
                    # Unsplitting at 420 can double-count a coarse test.
                    assert max(vals)<=rows[m][x]<=sum(vals)
                else:assert sum(vals)==rows[m][x]
        base=gap+t.Q(sum(max(rows[m].values()) for m in (280,420)),t.core.S)
        large={m:max(point[m,i] for i in range(0,24,2)) for m in (280,420)}
        small=max(sum(point[280,i] for i in range(q,24,8)) for q in range(1,8,2))
        cr=sum(v*t.t.envelope(z,l,u,(d,e,f),code)[3]
               for (_,z,l,u,d,e,f,order),v in keys)
        for key,second in (("two",large[280]),("one",small)):
            y=base-t.Q(large[420]+second,t.core.S)
            a=y*10**15//W
            b=cr*10**15//W
            witness[key,tag]=(len(keys),a,b,a+b)
    t.core.check(code,t.cut,None,cert,bounds,jobs,report=report)
    return witness


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    t.core.tables(Path(sys.argv[1]))
    bounds=t.core.revised(*map(Path,sys.argv[1:3]))
    t.install()
    t.core.allowed=allowed
    # Every mixed test starts at ternary rank >= 1. Thus the original
    # exponent 0 of 280 gives identical activity to exponent 1 of 840.
    assert t.core.mixed[280]==(3,0,1,1,0)
    assert t.core.mixed[420]==(2,1,1,1,0)
    t.core.mixed[420]=t.core.mixed[280]
    expected={}
    for line in (here/"signed.txt").read_text().splitlines():
        s=line.split()
        if s[0] in ("one","two"):key=s[0]
        else:expected[key,s[0]]=tuple(map(int,s[1:]))
    actual={}
    for tag,cert in t.weights():actual.update(compare(tag,cert))
    assert actual==expected
    for key in ("two","one"):
        values={tag:v for (k,tag),v in actual.items() if k==key}
        print(key,"cases",len(values),"tests",sum(v[0] for v in values.values()),
              "minimum",min((v[3],tag) for tag,v in values.items()))
    print("PASS")
