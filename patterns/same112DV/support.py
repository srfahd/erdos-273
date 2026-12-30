"""Recover all individual placement exclusions from the displayed inequalities."""
from collections import Counter
from math import gcd
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check as m
else:
    import check as m


def minimal(A,g):
    for d in range(1,g+1):
        if g%d:continue
        B={r%d for r in A}
        if len(B)*g==len(A)*d:
            assert A=={r for r in range(g) if r%d in B}
            return d,tuple(sorted(B))
    raise AssertionError(g)


def run():
    assert sys.argv[3:] in (["--signed","BC"],["--signed","D"])
    paths=sys.argv[4]
    selected={"0"+x+"S2" for x in paths}
    note,update=map(Path,sys.argv[1:3])
    core=m.core
    core.tables(note)
    bounds=core.revised(note,update)
    m.install()
    groups={}
    initial={}
    labels=Counter()
    present=[]
    seen=set()
    for tag,cert in m.weights():
        if tag not in selected:continue
        assert tag not in seen
        seen.add(tag)
        code=m.code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:m.price(r) for r in {m.request(k,code,m.cut) for k,v in keys}}
        credit=sum(v*m.t.envelope(z,l,u,(d,e,f),code)[3]
                   for (_,z,l,u,d,e,f,order),v in keys)
        def report(prices,w,gap):
            gap+=credit
            assert gap<0
            mandatory=set()
            for n,f in sorted(prices.items()):
                g=gcd(n,144)
                A={r for r in range(g) if m.allowed(n,r,code,None,m.cut)}
                assert A and initial.setdefault(n,A)==A
                M=max(f[r] for r in A)
                assert all(f[r]>=0 for r in A)
                B={r for r in A if (M-f[r])+core.S*gap<=0}
                assert B
                if M+core.S*gap>0:mandatory.add(n)
                if B!=A:labels[tag]+=1
                groups.setdefault(n,set()).update(B)
            present.append(mandatory)
        core.check(code,m.cut,None,cert,bounds,jobs,report=report)
    assert seen==selected and len(present)==len(selected)
    compulsory=set.intersection(*present)
    rows=[]
    for n,B in groups.items():
        g=gcd(n,144)
        if B==initial[n]:continue
        assert n in compulsory
        assert n in core.mixed or n in core.domain(m.cut)[0][1]
        assert all((n+1)%k for k in range(2,int((n+1)**.5)+1))
        d,R=minimal(B,g)
        rows.append((n,d,R))
    print("individual restrictions",sorted(labels.items()))
    print("common restrictions",len(rows))
    print("m divisor allowed residues")
    for n,d,R in rows:
        print(n,d,*R)
    print("PASS")


if __name__=="__main__":
    run()
