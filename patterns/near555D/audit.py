"""Reconstruct the physical cells and check all transferred and replaced weights."""

from collections import Counter
import gzip
import json
from math import gcd, lcm

import check
from common555D import audit as first
from finish555D import audit as end

if not __debug__:
    raise RuntimeError("Enable assertions")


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
    # Compare against 555D on every remaining label, then check the
    # row and column deletions and the address of 256 separately.
    source = check.end if len(code)==14 else check.first
    dropped = {96,108,162,192,486}
    if cut=="553T":
        dropped.add(256)
    else:
        assert cut=="553D"
    count = 0
    labels = set(check.core.mixed) | set(check.core.domain(cut)[0][1])
    six = {96,108,162,192,256,486}
    for z in (0,1,3,5):
        widths,fees = check.core.domain(cut)[z]
        assert six-set(fees)==dropped
        assert set(fees)==set(check.core.domain("555D")[z][1])-dropped
        if z in (0,1):
            assert widths==((128,)*81,5)
            assert all(fee==check.core.domain("555D")[z][1][m] for m,fee in fees.items())
        else:
            # At 3, 486 costs one widest row, 96 and 192 cost 8+4 columns.
            # At 5, 108 and 162 cost 9+3 rows. T also loses one column in both.
            loss = int(cut=="553T")
            actual = ((36-loss,)*26+(4-loss,)*27 if z==3 else (48-loss,)*42)
            assert widths==(actual,5)
            for m,fee in fees.items():
                rows = 243//gcd(243,m)
                columns = 256//gcd(256,m)
                upper = sum(min(w,columns) for w in actual[:rows])
                den = lcm(m,256*243)
                assert fee==(10**16*upper+den-1)//den
    for m in labels:
        g = gcd(144,m)
        expected = {r for r in range(g) if source.allowed(m,r,code,None,"555D")}
        if m==256:
            assert cut=="553D" and expected==set(range(0,16,2))
        assert {r for r in range(g) if check.core.allowed(m,r,code,None,cut)}==expected
        count += g
    return count


def run():
    cases = placements()
    replaced = {
        "553D": {"a110","bS","bQ0","bQ2","bQ3"},
        "553T": {"a110","a111A","a111C","aL","bS","bQ0","bQ1","bQ2","bQ3"},
    }
    files = replaced["553T"] | {"D"+t for t in replaced["553D"]}
    assert files=={p.stem for p in check.here.glob("*.gz")}
    assert check.cuts==("553D","553T")
    # Use the actual dispatcher to install each geometry and read the files.
    # Substitute a support and physical audit for the final numerical comparison.
    check.setup = lambda: None
    check.first.price = check.cache(lambda key: True)
    stats = Counter()
    seen = set()
    expected = {}
    records = Counter()
    def probe(code,cut,unused,cert,B,jobs):
        nonlocal case,reuse
        branch,y = code[10],code[12]
        key = case,cut,branch,y
        assert cases[case,branch,y]==code
        assert key not in expected[reuse]
        source = check.first if case.startswith("a") else check.end
        path = source.here/(case[1:]+".gz")
        if not reuse and case in replaced[cut]:
            prefix = "D" if cut=="553D" else ""
            path = check.here/(prefix+case+".gz")
        with gzip.open(path) as stream:
            assert cert==json.load(stream)
        if not reuse and path not in seen:
            seen.add(path)
            records.update(k[0] for k,v in cert)
        tests = groups = 0
        if not reuse:
            stats["residues"] += supports(cut,code)
        for k,w in cert:
            if k[0]!="p":
                continue
            tests += 1
            if reuse:
                continue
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
        if not reuse:
            stats["grouped"] += groups
            stats["tests"] += tests
        expected[reuse][key] = tests
        return tests,1
    check.core.check = probe
    for reuse in (True,False):
        expected[reuse] = {}
        for case in check.names:
            check.test((case,reuse))
        assert len(expected[reuse])==50
    print("files",len(seen),"new",len(files),"records",sorted(records.items()))
    print("checks",len(expected[False]),"totals",sorted(stats.items()))
    for mode in ("fast","signed"):
        margins = {}
        for reuse in (True,False):
            path = check.here/(("reuse-" if reuse else "")+mode+".txt")
            header,*rows = path.read_text().splitlines()
            assert header=="case geometry branch ninth tests margin"
            values = {}
            rows = [r.split() for r in rows]
            assert [(t,c,int(b),int(y)) for t,c,b,y,n,m in rows]==list(expected[reuse])
            for t,c,b,y,n,m in rows:
                key = t,c,int(b),int(y)
                assert int(n)==expected[reuse][key]
                values[key] = int(m)
            margins[reuse] = values
        assert all(m==margins[True][k] for k,m in margins[False].items() if k[0] not in replaced[k[1]])
        for cut in check.cuts:
            assert {k[0] for k,m in margins[True].items() if m<=0 and k[1]==cut}==replaced[cut]
            old = sum(m>0 for k,m in margins[True].items() if k[1]==cut)
            m,t,b,y = min((m,t,b,y) for (t,c,b,y),m in margins[False].items() if c==cut)
            assert m>0
            print(mode,cut,"reused positive",old,"minimum",m,t,b,y)
    print("PASS")


if __name__=="__main__":
    run()
