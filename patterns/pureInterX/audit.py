"""Check the intersections with the 432 and 576 traces and the transferred lists."""
from collections import Counter
from math import gcd
from itertools import product
if not __debug__:raise RuntimeError('Enable assertions')
if __package__:
    from . import check
else:
    import check


def grid():
    # In region 5 both active thirds use the same 48 free columns.
    columns={x for x in range(256) if x%16 in (7,11,15)}
    assert len(columns)==48
    rows={y for y in range(243) if y%9 in (5,8)}
    assert len(rows)==54
    counts=Counter()
    for flag,n in check.targets.items():
        g,h=gcd(n,256),gcd(n,243)
        assert g*h==n
        for x,y in product(sorted({c%g for c in columns}),sorted({r%h for r in rows})):
            active={c for c in columns if c%g==x}
            third={r for r in rows if r%9==y%9}
            hit={r for r in third if r%h==y}
            assert len(third)==27
            for excluded in columns:
                if n==576 and excluded in active:continue
                touched=len(active-{excluded})
                heights=sorted([len(third)-len(hit)]*touched+[27]*(47-touched),reverse=True)
                if flag=="C":
                    assert (touched,len(hit)) in ((15,9),(16,9))
                    assert all(a<=b for a,b in zip(heights,[27]*32+[18]*15))
                else:
                    assert (touched,len(hit))==(4,27)
                    assert heights==[27]*43+[0]*4
                counts[flag,touched]+=1
    print("traces",sum(counts.values()),sorted(counts.items()))


def run():
    grid()
    check.install()
    tests=addresses=0
    expected=[]
    remaining={p+q+"XL"+i+h+suffix+"1" for q,i in ("00","02","30")
               for p,h in product("CP","01")
               for suffix in (("NX","OI") if q+h=="31" else ("Ox",))}
    assert len(remaining)==14
    reference=dict(check.m.weights("S"))
    for tag,cert in check.weights():
        remaining.remove(tag)
        assert cert==reference[tag[1:]]
        flag,code=check.code_for(tag)
        assert flag==tag[0] and code==check.m.code_for(tag[1:])
        for n in set(check.core.mixed)|set(check.core.domain(check.cut)[0][1]):
            for x in range(gcd(n,144)):
                prior=check.m.allowed(n,x,code,None,check.cut)
                candidate=check.allowed(n,x,code,None,check.cut)
                assert candidate==(prior and (n!=180 or x%12==11))
                addresses+=1
        size=sum(k[0]=="p" for k,v in cert)
        expected.append((tag,size))
        tests+=size
    assert not remaining
    print("cases",len(expected),"tests",tests,"projections",addresses)
    for mode in ("fast","signed"):
        data=(check.here/(mode+".txt")).read_text().splitlines()
        values=[line.split() for line in data[1:]]
        assert expected==[(k,int(n)) for k,n,b,c,v in values]
        assert all(int(b)+int(c)==int(v)>0 for k,n,b,c,v in values)
        print(mode,min(int(v) for *_,v in values))
    print("PASS")


if __name__=="__main__":run()
