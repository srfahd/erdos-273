"""Reconstruct the physical cells and check all transferred and replaced weights."""

from collections import Counter
import gzip
import json
from math import gcd, lcm
from itertools import product

import check
from common555D import audit as first
from loss0100.confirm import key as geometry
from finish555D import audit as end

if not __debug__:
    raise RuntimeError("Enable assertions")


def geometries():
    counts = Counter()
    sites = (0,1,3,5)
    for a,b,c,u,v,p in product(sites,sites,sites,sites,sites,(0,3)):
        cut = geometry(a,b,c,u,v,p)
        if a==b and a in (3,5) and c in (3,5) and u!=8-a:
            assert cut==f"{a}{b}{c}B"
            assert u in (0,1,a)
            counts[cut] += 1
        else:
            assert cut not in check.cuts[3] + check.cuts[5]
    assert counts==Counter({cut:24 for cut in check.cuts[3]+check.cuts[5]})
    print("geometries",sorted(counts.items()))


def placements():
    a = first.split()
    b = end.split()
    assert sum(count for (t,r,y),count in a.items() if t=="R")==324
    assert sum(b.values())==324*16
    cases = {}
    for tag,branch,y in a:
        if tag=="R":
            continue
        bits = tag[:3] if len(tag)>=3 else "111"
        code = (1,0,1,1,0,0,0,*map(int,bits),branch,tag,y)
        cases["a"+tag,branch,y] = code
    for tag in b:
        cases["b"+tag,4,0] = (1,0,1,1,0,0,0,1,1,1,4,"R",0,tag)
    assert len(cases)==25
    assert {name for name,r,y in cases}==set(check.names)
    return cases


def supports(cut,code):
    source = check.end if len(code)==14 else check.first
    dropped = {108,162,486}
    count = 0
    labels = set(check.core.mixed) | set(check.core.domain(cut)[0][1])
    six = {96,108,162,192,256,486}
    assert cut in check.cuts[int(cut[0])]
    for z in (0,1,3,5):
        widths,fees = check.core.domain(cut)[z]
        assert six-set(fees)==dropped
        assert set(fees)==set(check.core.domain("555D")[z][1])|{96,192}
        if z in (0,1):
            assert widths==((128,)*81,5)
            assert all(fee==check.core.domain("555D")[z][1][m] for m,fee in fees.items() if m not in (96,192))
        else:
            long = 27 if z==3 else 54
            lost = 12*(z==int(cut[0])) + (z==int(cut[2]))
            assert widths==((48,)*(long-lost)+(16,)*(54-long),5)
        for m,fee in fees.items():
            n = sum(min(256//gcd(256,m),w) for w in widths[0][:243//gcd(243,m)])
            d = lcm(m,256*243)
            assert fee == (10**16*n+d-1)//d
    for m in labels:
        g = gcd(144,m)
        expected = {r for r in range(g) if source.allowed(m,r,code,None,"555D")}
        if m==256:
            assert expected==set(range(0,16,2))
            expected=set(range(16))
        elif m==96:
            expected={r for r in range(g) if 3*(r%2)+r%3 in (0,1,int(cut[0]))}
        assert {r for r in range(g) if check.core.allowed(m,r,code,None,cut)}==expected
        count += g
    return count


def run():
    geometries()
    cases = placements()
    assert {str(d)+s for s in check.names for d in (3,5)}=={p.stem for p in check.here.glob("*.gz")}
    assert check.cuts=={3: ("333B","335B"), 5: ("553B","555B")}
    check.setup = lambda: None
    check.first.price = check.cache(lambda key: True)
    stats = Counter()
    seen = set()
    expected = {}
    records = Counter()
    def probe(code,cut,unused,cert,B,jobs):
        nonlocal case
        branch,y = code[10],code[12]
        key = case,cut,branch,y
        assert cases[case,branch,y]==code
        assert key not in expected
        path = check.here/(cut[0]+case+".gz")
        with gzip.open(path) as stream:
            assert cert==json.load(stream)
        if path not in seen:
            seen.add(path)
            records.update(k[0] for k,v in cert)
        tests = groups = 0
        stats["residues"] += supports(cut,code)
        for k,w in cert:
            if k[0]!="p":
                continue
            tests += 1
            _,z,l,r,d,e,f,order = k
            lookup = first.direct if case.startswith("a") else end.direct
            stats["cells"] += first.verify(z,l,r,(d,e,f),code,lookup)
            req = check.first.request(k,code,cut)
            assert jobs[req]
            if z in (0,1):
                assert req==check.first.request(k,code,"555D")
                groups += first.eligible(k,code)
            else:
                assert not req[1]
        stats["grouped"] += groups
        stats["tests"] += tests
        expected[key] = tests
        return tests,1
    check.core.check = probe
    for digit in (3,5):
        for case in check.names:
            check.test((case,digit))
    assert len(expected)==100
    print("files",len(seen),"records",sorted(records.items()))
    print("checks",len(expected),"totals",sorted(stats.items()))
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        header,*rows = path.read_text().splitlines()
        assert header=="case geometry branch ninth tests margin"
        rows = [r.split() for r in rows]
        assert [(t,c,int(b),int(y)) for t,c,b,y,n,m in rows]==list(expected)
        for t,c,b,y,n,m in rows:
            key = t,c,int(b),int(y)
            assert int(n)==expected[key] and int(m)>0
        for cut in ("333B","335B","553B","555B"):
            m,t,b,y = min((int(m),t,b,y) for t,c,b,y,n,m in rows if c==cut)
            print(mode,cut,"minimum",m,t,b,y)
    print("PASS")


if __name__=="__main__":
    run()
