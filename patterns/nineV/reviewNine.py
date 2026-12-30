"""Separate charge reconstruction and compression checks for the deletion argument."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")
if __package__:
    from . import check
else:
    import check


def audit(bounds):
    t = check
    core = t.core
    cert = t.cert()
    t.install()
    tests = [(k,v) for k,v in cert if k[0]=="p"]
    codes = tuple(t.labels)
    assert all(t.allowed(m,r,t.code,None,t.cut)
               for m in codes for r in range(gcd(m,144)))
    charges = {m:Counter() for m in codes}
    jobs = {}
    W = 0
    for k,v in tests:
        key,strip,delta = req = core.request(k,t.code,t.cut)
        shape,caps,order,bands = key
        assert not strip and not delta
        assert len(order)==len(set(order))==517 and tuple(k[-1])==order
        assert set(codes)<=set(order)
        assert all(0<=H<=1-Fraction(200,1000-caps[0]) for row in bands for H in row)
        if req not in jobs:
            jobs[req] = core.task(key)
        _,z,l,u,*rest = k
        W += v
        for m in codes:
            assert m not in core.geometry(z,l,u,t.cut)[1]
            for r in core.residues(z,l,u,gcd(144,m)):
                charges[m][r] += v*jobs[req][m]
    costs = sorted((max(tab.values()),m) for m,tab in charges.items())
    report = []
    N,base=core.check(t.code,t.cut,None,cert,bounds,jobs,report=lambda *v:report.append(v))
    (p,w,gap),=report
    assert W==w and N==len(tests) and all(charges[m]==p[m] for m in codes)
    print("tests",N,"distinct requests",len(jobs),"labels",len(codes))
    minimum = gap
    count = 0
    for group in combinations(costs,9):
        val = gap+Fraction(sum(x for x,_ in group),core.S)
        assert val>0
        if not count:minimum = val
        assert val>=minimum
        count+=1
    print("nine-absence sets",count,"minimum",minimum*10**15//W)
    omitted = {m for _,m in costs[:9]}
    survivors = strict = 0
    retained = {}
    recomputed = {}
    for req,prices in jobs.items():
        (shape,caps,order,bands),_,_ = req
        shifted = tuple(x for x in order if x not in omitted) + tuple(x for x in order if x in omitted)
        actual = core.task((shape,caps,shifted,bands))
        retained[req] = {m:(0 if m in omitted else f) for m,f in prices.items()}
        recomputed[req] = {m:(0 if m in omitted else f) for m,f in actual.items()}
        for m in set(prices)-omitted:
            assert actual[m]<=prices[m]
            survivors += 1
            strict += actual[m]<prices[m]
    _,first=core.check(t.code,t.cut,None,cert,bounds,retained)
    _,second=core.check(t.code,t.cut,None,cert,bounds,recomputed)
    assert first==minimum*10**15//W and second>=first
    print("surviving increments",survivors,"strict decreases",strict)
    print("unaltered",first,"recomputed",second)
    print("PASS")


if __name__=="__main__":
    assert sys.argv[3:]==["--signed"]
    n,u=map(Path,sys.argv[1:3])
    check.core.tables(n)
    audit(check.core.revised(n,u))
