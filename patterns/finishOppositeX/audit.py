"""Audit the case split and prices on both opposite-region grids."""

from collections import Counter
import gzip
import json
from math import gcd,lcm

import check
from common555D import audit as first
from finish555D import audit as end

if not __debug__:
    raise RuntimeError("Enable assertions")


def placements():
    a,b = first.split(),end.split()
    assert sum(count for (t,r,y),count in a.items() if t=="R")==324
    assert sum(b.values())==324*16
    expected = {}
    for tag,branch,y in a:
        if tag=="R":
            continue
        bits = tag[:3] if len(tag)>=3 else "111"
        code = (1,0,1,1,0,0,0,*map(int,bits),branch,tag,y)
        expected.setdefault("a"+tag,set()).add(code)
    for tag in b:
        expected["b"+tag] = {(1,0,1,1,0,0,0,1,1,1,4,"R",0,tag)}
    assert len(expected)==19 and sum(map(len,expected.values()))==25
    assert set(check.jobs)=={(c,t) for c in ("35X","53X") for t in expected}
    assert len(check.jobs)==38
    assert {q.stem for q in check.here.glob("*.gz")} == {c+"-"+t for c,t in check.jobs}
    for case,codes in expected.items():
        assert sorted(codes)==list(check.variants(case))


def shapes(cut):
    domain = check.core.domain(cut)
    assert set(domain)=={0,1,3,5}
    removed = {108,162}
    six = {96,108,162,192,256,486}
    for z,((widths,j),fees) in domain.items():
        assert j==5 and six-set(fees)==removed
        assert set(fees)==set(check.core.domain("LSX")[z][1])-removed
        if z in (0,1):
            actual = (128,)*81
        else:
            # Remove nine rows at 108 and three rows at 162 in separate regions.
            lost = 9 if z==int(cut[0]) else 3
            actual = (48,)*(54-lost) if z==5 else (48,)*(27-lost)+(16,)*27
        assert widths==actual
        for m,cost in fees.items():
            rows = 243//gcd(243,m)
            columns = 256//gcd(256,m)
            n = sum(min(w,columns) for w in actual[:rows])
            den = lcm(m,256*243)
            assert cost==(n*10**16 + den-1)//den
    print(cut,"area numerators",[sum(domain[z][0][0]) for z in (0,1,3,5)])


def supports(cut,code):
    # Compare every surviving projection to the two audited 555D splits.
    # The four labels remaining from the six geometry coordinates are free.
    source = check.end if len(code)==14 else check.first
    labels = set(check.core.mixed) | set(check.core.domain(cut)[0][1])
    count = 0
    for m in labels:
        g = gcd(144,m)
        if m in (486,96,192,256):
            expected = set(range(g))
        else:
            expected = {r for r in range(g) if source.allowed(m,r,code,None,"555D")}
        assert {r for r in range(g) if check.core.allowed(m,r,code,None,cut)}==expected
        count += g
    return count


def run():
    placements()
    for cut in check.cuts:
        shapes(cut)
    records = Counter()
    cells = addresses = 0
    expected = []
    for cut,case in check.jobs:
        check.install(case)
        with gzip.open(check.here/(cut+"-"+case+".gz")) as stream:
            cert = json.load(stream)
        records.update(k[0] for k,v in cert)
        for code in check.variants(case):
            tests = groups = 0
            addresses += supports(cut,code)
            for k,w in cert:
                if k[0]!="p":
                    continue
                tests += 1
                _,z,l,r,d,e,f,order = k
                lookup = first.direct if case.startswith("a") else end.direct
                cells += first.verify(z,l,r,(d,e,f),code,lookup)
                req = check.first.request(k,code,cut)
                if z in (0,1):
                    assert req==check.first.request(k,code,"555D")
                    groups += first.eligible(k,code)
                else:
                    assert not req[1]
            expected.append((cut,case,code[10],code[12],tests,groups))
    print("files",len(check.jobs),"records",sorted(records.items()))
    print("checks",len(expected),"residues",addresses,"physical cells",cells)
    print("tests",sum(r[-2] for r in expected),"grouped",sum(r[-1] for r in expected))
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        header,*body = path.read_text().splitlines()
        assert header=="geometry case branch ninth tests grouped margin"
        rows = [r.split() for r in body]
        assert [(c,t,*map(int,v)) for c,t,*v,m in rows]==expected
        for cut in check.cuts:
            m,t,b,y = min((int(m),t,b,y) for c,t,b,y,n,g,m in rows if c==cut)
            assert m>0
            print(mode,cut,"minimum",m,t,b,y)
    print("PASS")


if __name__=="__main__":
    run()
