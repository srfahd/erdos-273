"""Recompute the original grid, binary orbits, residue supports and physical tests."""

from collections import Counter
import gzip
from itertools import product
import json
from math import gcd,lcm

import check
from common555D.audit import eligible, verify

if not __debug__:
    raise RuntimeError("Enable assertions")


def grid():
    frame = {4:0,6:1,12:2,16:2,18:0,36:10,72:6}
    labels = (3,5,4,1,2,0)
    free = {z:[] for z in (0,1,3,5)}
    for x in range(144):
        if all(x%m!=r for m,r in frame.items()):
            free[labels[3*(x%2)+x%3]].append(x)
    domain = check.core.domain("LSX")
    for z,pts in free.items():
        (widths,j),fees = domain[z]
        assert j==5 and {96,108,162,192,256,486}<=set(fees)
        rows = Counter(x%9 for x in pts)
        assert tuple(sorted([16*n for n in rows.values() for _ in range(27)],reverse=True))==widths
        if z in (0,1):
            assert widths==(128,)*81
        for m,cost in fees.items():
            n = max(Counter(x%gcd(m,144) for x in pts).values())
            den = lcm(m,144)
            assert cost==(n*10**16 + den-1)//den
    print("grid",[(z,len(v)) for z,v in free.items()])


def orientations():
    counts = Counter()
    for a,b,c,d in product(range(2),range(4),range(2),range(2)):
        i, = [k for k in range(4) if (a+k)%2==0 and (b+k)%4<2]
        tag = f"{(b+i)%4}{(c+i)%2}{(d+i)%2}"
        counts[tag] += 1
        images = [x if x%2 else (x+18*i)%144 for x in range(144)]
        assert sorted(images)==list(range(144))
        for g in range(2,145,2):
            if 144%g==0:
                assert all(len({v%g for v in images[r::g]})==1 for r in range(g))
    assert set(counts)==set(check.names)=={p.stem for p in check.here.glob("*.gz")}
    assert set(counts.values())=={4}
    print("nominal",sum(counts.values()),"orientations",len(counts))


def supports(code):
    s,h,p = code[7:10]
    fixed = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),
             70:(2,0),88:(2,0),100:(4,2*p)}
    regions = {30:{0},42:{4},60:{4},66:{4},108:{0,4},150:{0},162:{3,5},210:{4}}
    labels = set(check.core.mixed)|set(check.core.domain("LSX")[0][1])
    count = 0
    for m in labels:
        g = gcd(144,m)
        step,r = fixed.get(m,(1,0))
        choices = regions.get(m,range(6))
        expected = {x%g for x in range(r,144,step) if x%6 in choices}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,"LSX")}
        count += g
    return count


def run():
    check.install()
    grid()
    orientations()
    records = Counter()
    expected = []
    cells = addresses = 0
    for tag in check.names:
        code = check.code_for(tag)
        assert code[7:]==(*map(int,tag),0,tag,0)
        addresses += supports(code)
        with gzip.open(check.here/(tag+".gz")) as stream:
            cert = json.load(stream)
        records.update(k[0] for k,v in cert)
        tests = grouped = 0
        for k,w in cert:
            if k[0]!="p":
                continue
            tests += 1
            _,z,l,r,d,e,f,order = k
            cells += verify(z,l,r,(d,e,f),code)
            if z in (0,1):
                assert check.prev.request(k,code,"LSX")==check.prev.request(k,code,"555D")
                grouped += eligible(k,code)
            else:
                assert not check.prev.request(k,code,"LSX")[1]
        expected.append((tag,tests,grouped))
    print("records",sorted(records.items()))
    print("residues",addresses,"physical cells",cells)
    print("tests",sum(n for t,n,g in expected),"grouped",sum(g for t,n,g in expected))
    for mode in ("fast","signed"):
        header,*body=(check.here/(mode+".txt")).read_text().splitlines()
        assert header=="case tests grouped margin"
        rows=[s.split() for s in body]
        assert [(t,int(n),int(g)) for t,n,g,m in rows]==expected
        m,t=min((int(m),t) for t,n,g,m in rows)
        assert m>0
        print(mode,"minimum",m,t)
    print("PASS")


if __name__=="__main__":
    run()
