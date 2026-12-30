"""Recover compulsory supports after the placements at 280 and 462."""
from math import gcd
from pathlib import Path
import gzip
import json
import sys
if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from markX60V import check as m
from moreRightFV.support import minimal
Q,t,core,cut,six=m.Q,m.t,m.core,m.cut,m.six
price,request,factors,cell=m.price,m.request,m.factors,m.cell
position,code_for=m.position,m.code_for


def allowed(n,r,code,u,c):
    if n==280:return r%4==0
    if n==462:return r%6==4
    return m.allowed(n,r,code,u,c)


def install():
    m.install()
    core.allowed=allowed


def weights():
    with gzip.open(here/"weights.gz") as stream:data=json.load(stream)
    assert set(data)=={"00","02","10","30"}
    for qe in ("00","02","10","30"):
        for j in "01":yield qe[0]+"XLB"+j+qe[1]+"S",data[qe]


def run(bounds):
    initial={}
    possible={}
    mandatory=None
    for tag,cert in weights():
        code=code_for(tag)
        keys=[(k,v) for k,v in cert if k[0]=="p"]
        jobs={r:price(r) for r in {request(k,code,cut) for k,v in keys}}
        assert all(t.envelope(z,l,u,(d,e,f),code)[3]==0
                   for (_,z,l,u,d,e,f,order),v in keys)
        needed=set()
        margins=[]
        def report(prices,w,gap):
            assert gap<0 and w==sum(v for k,v in keys)
            for n,f in sorted(prices.items()):
                if n in (88,112):continue
                g=gcd(n,144)
                A={r for r in range(g) if allowed(n,r,code,None,cut)}
                assert initial.setdefault(n,A)==A
                M=max(f[r] for r in A)
                assert all(f[r]>=0 for r in A)
                B={r for r in A if M-f[r]+core.S*gap<=0}
                assert B
                if M+core.S*gap>0:needed.add(n)
                if n==270:
                    assert B and {r%6 for r in B}<={3,5}
                    margins.append((gap+Q(M,core.S))*10**15//w)
                possible.setdefault(n,set()).update(B)
        tests,base=core.check(code,cut,None,cert,bounds,jobs,report=report)
        assert len(margins)==1 and margins[0]>0
        mandatory=needed if mandatory is None else mandatory&needed
        print(tag,tests,base,margins[0],flush=True)

    print("m divisor allowed residues")
    for n,B in sorted(possible.items()):
        if B==initial[n]:continue
        assert n in mandatory
        assert n in core.mixed or n in core.domain(cut)[0][1]
        assert all((n+1)%k for k in range(2,int((n+1)**.5)+1))
        d,R=minimal(B,gcd(n,144))
        print(n,d,*R)
    assert 270 in mandatory and 630 in mandatory
    print("PASS")


if __name__=="__main__":
    note,update=map(Path,sys.argv[1:3])
    core.tables(note)
    bounds=core.revised(note,update)
    install()
    assert sys.argv[3:] in (["--fast"],["--signed"])
    print("case tests base margin-without-270")
    run(bounds)
