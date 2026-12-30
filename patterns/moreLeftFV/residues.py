"""Reprice the seven possible placement failures using full residues."""
from fractions import Fraction as Q
from functools import cache
from math import gcd
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m


@cache
def compatible(n,z,l,u):
    # The binary and ternary projected classes must each intersect the test.
    y=2*u if z<2 else 1
    return tuple(i for i in range(n) if (i-y)%gcd(2**l,n)==0 and (i-z)%gcd(3,n)==0)


def verify(tag,cert,bounds):
    code=m.code_for(tag)
    tests=[(k,v) for k,v in cert if k[0]=="p"]
    jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in tests}}
    direct={n:[0]*n for n in (198,462,336,420,280,240,352)}
    for k,v in tests:
        values=jobs[m.request(k,code,m.cut)]
        for n in direct:
            for i in compatible(n,*k[1:4]):direct[n][i]+=values[n]*v
    total=sum(v for k,v in tests)
    def audit(prices,weight,gap):
        assert weight==total
        for n,row in direct.items():
            for i,x in enumerate(row):
                assert x==prices[n][i%gcd(144,n)]
    count,base=m.core.check(code,m.cut,None,cert,bounds,jobs,report=audit)
    assert count==len(tests)
    extra=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
              for (_,z,l,u,d,e,f,order),v in tests)*10**15//total
    gains=[]
    for n,row in direct.items():
        viable=[(i%2==0 and (n==280 or i%3==1) and (n in (198,462) or i%4==0)) for i in range(n)]
        if n==240:viable=[i%6==0 for i in range(n)]
        if n==352:viable=[i%8==6 for i in range(n)]
        free=[n not in (420,280,240) or i%2==0 for i in range(n)]
        assert set(viable)=={True,False}
        violation=max(x for x,ok,avail in zip(row,viable,free) if avail and not ok)
        assert violation>=0
        gains.append((max(x for x,avail in zip(row,free) if avail)-violation)//(10*total))
    assert base+extra+min(gains)>0
    return [count,base,extra,*gains,base+extra+min(gains)]


if __name__=="__main__":
    assert sys.argv[3:] in (["--fast"],["--signed"])
    m.core.tables(Path(sys.argv[1]))
    bounds=m.core.revised(*map(Path,sys.argv[1:3]))
    m.install()
    expected={t:list(map(int,v)) for t,*v in (line.split() for line in
              (m.here/(sys.argv[3][2:]+".txt")).read_text().splitlines()[1:])}
    assert set(expected)==set(m.tags)
    for tag,cert in m.weights().items():
        assert verify(tag,cert,bounds)==expected[tag]
    print("full residue values",len(expected)*sum(m.targets))
    print("violations",len(expected)*len(m.targets))
    print("PASS")
