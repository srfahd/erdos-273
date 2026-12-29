"""Reconstruct the physical and projected data on the four O geometries."""

from collections import Counter
import gzip
import json
from math import gcd, lcm
from itertools import product

import check
from common555D import audit as first
from finish555D import audit as end
from loss0100.confirm import key as geometry

if not __debug__:
    raise RuntimeError("Enable assertions")


def geometries():
    counts = Counter()
    sites = (0,1,3,5)
    for a,b,c,u,v,p in product(sites,sites,sites,sites,sites,(0,3)):
        cut = geometry(a,b,c,u,v,p)
        if a==b and a in (3,5) and c in (3,5) and u==8-a and v!=u:
            assert cut==f"{a}{b}{c}O"
            assert v in (0,1,a)
            counts[cut] += 1
        else:
            assert cut not in check.cuts[3]+check.cuts[5]
    assert counts==Counter({cut:6 for cut in check.cuts[3]+check.cuts[5]})
    print("geometries",sorted(counts.items()))


def placements():
    a, b = first.split(), end.split()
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


def supports(cut, code):
    source = check.end if len(code)==14 else check.first
    dropped = {96,108,162,486}
    six = dropped | {192,256}
    count = 0
    labels = set(check.core.mixed) | set(check.core.domain(cut)[0][1])
    for z in (0,1,3,5):
        widths,fees = check.core.domain(cut)[z]
        assert six-set(fees)==dropped
        assert set(fees)==set(check.core.domain("555D")[z][1])|{192}
        if z in (0,1):
            actual = (128,)*81
        else:
            long = 27 if z==3 else 54
            lost = 12*(z==int(cut[0])) + (z==int(cut[2]))
            columns = 8 if z==8-int(cut[0]) else 0
            actual = (48-columns,)*(long-lost)+(16-columns,)*(54-long)
        assert widths==(actual,5)
        for m,fee in fees.items():
            rows = 243//gcd(243,m)
            columns = 256//gcd(256,m)
            upper = sum(min(w,columns) for w in actual[:rows])
            den = lcm(m,256*243)
            assert fee==(10**16*upper+den-1)//den
    for m in labels:
        g = gcd(144,m)
        if m==192:
            expected = {r for r in range(g) if r%6 in (0,4,int(cut[0]))}
        elif m==256:
            expected = set(range(16))
        else:
            expected = {r for r in range(g) if source.allowed(m,r,code,None,"555D")}
        assert {r for r in range(g) if check.core.allowed(m,r,code,None,cut)}==expected
        count += g
    return count


def run():
    geometries()
    cases = placements()
    assert check.cuts=={3:("333O","335O"),5:("553O","555O")}
    for first_digit in (3,5):
        possible = {r for r in range(192) if 3*(r%2)+r%3 != 8-first_digit}
        assert {r%6 for r in possible}=={0,3,4,5,1,2}-{8-first_digit}
        assert {r%6 for r in possible if 3*(r%2)+r%3 in (0,1,3,5)}=={0,4,first_digit}
    check.setup = lambda: None
    check.first.price = check.cache(lambda key: True)
    stats, records = Counter(), Counter()
    seen, expected = set(), {}
    def probe(code,cut,unused,cert,B,jobs):
        branch,y = code[10],code[12]
        key = case,cut,branch,y
        assert cases[case,branch,y]==code and key not in expected
        prefix = cut[:1]*2+"3O"
        if cut=="335O" and case=="bQ2":
            prefix = cut
        if cut=="555O" and case in {"bS","bQ0","bQ2","bQ3"}:
            prefix = cut
        path = check.here/(prefix+"-"+case+".gz")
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
    assert len(expected)==100 and seen==set(check.here.glob("*.gz"))
    print("files",len(seen),"records",sorted(records.items()))
    print("checks",len(expected),"totals",sorted(stats.items()))
    for mode in ("fast","signed"):
        header,*rows = (check.here/(mode+".txt")).read_text().splitlines()
        assert header=="case geometry branch ninth tests margin"
        rows = [r.split() for r in rows]
        assert [(t,c,int(b),int(y)) for t,c,b,y,n,m in rows]==list(expected)
        for t,c,b,y,n,m in rows:
            assert int(n)==expected[t,c,int(b),int(y)] and int(m)>0
        for cut in ("333O","335O","553O","555O"):
            best = min((int(m),t,b,y) for t,c,b,y,n,m in rows if c==cut)
            print(mode,cut,"minimum",*best)
    print("PASS")


if __name__=="__main__":
    run()
