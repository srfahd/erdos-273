"""The orientation split, all address projections and every physical coefficient."""

from collections import Counter
from functools import cache
from math import gcd
import gzip
import json

import check
from common555D.audit import split
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def addresses(code):
    s,h,p,branch,tag,y = code[7:]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2*p)}
    regions = {30:{0},42:{4},60:{4},66:{4},150:{0},210:{4}}
    if branch:
        binary[250] = (2,int(branch==1))
    if branch>=2:
        regions[126] = {4} if branch>=3 else set(range(6))-{4}
    if tag=="S":
        regions[198] = {4}
        regions[270] = {1,3,5}
    labels = set(check.core.mixed) | set(check.core.domain("333T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(regions) <= labels
    count = 0
    for m in sorted(labels):
        g = gcd(144,m)
        d,a = binary.get(m,(1,0))
        choices = regions.get(m,range(6))
        expected = {x%g for x in range(a,144,d) if x%6 in choices}
        assert expected=={r for r in range(g) if check.allowed(m,r,code,None,"333T")}
        count += g
    return count


@cache
def counts(z,t,j,tag):
    params = check.code_for(tag)[7:11]
    s,h,p,branch = params
    coords = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
              60:(2*h,1),66:(0,1),70:(0,0),100:(2*p,0),150:(0,0),210:(0,1)}
    if branch>=2:
        coords[250]=(0,0)
    if branch>=3:
        coords[126]=(0,1)
    active = {m for m,(x,y) in coords.items()
              if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    assert len(active & {70,210})==1+z
    single = active-{70,210}
    low = [gcd(385**3,m) for m in single]
    assert set(low)<={5,25,125,7,11}
    row = sum(1000//w for w in low if w%5==0),low.count(7),low.count(11),0,0
    assert row==check.positions(z,t,j,0,params)
    return row[:3]


def run():
    check.install()
    nominal = Counter()
    for (tag,branch,y),n in split().items():
        if tag in check.names:
            assert y==0
            assert branch==check.code_for(tag)[10] or (tag=="S" and branch==5)
        nominal[tag] += n
    assert set(nominal)==set(check.names)|{"110","111C","L","R"}
    assert set(check.names)=={p.stem for p in check.here.glob("*.gz")}
    print("outside R",sum(n for tag,n in nominal.items() if tag!="R"))
    print("earlier cases",sum(nominal[tag] for tag in ("110","111C","L")))
    print("remaining cases",sum(nominal[tag] for tag in check.names))
    octets.check = check
    octets.counts = counts
    records = Counter()
    full = locations = 0
    expected = []
    print("case placements tests depth4 grouped")
    for tag in check.names:
        code = check.code_for(tag)
        locations += addresses(code)
        cert = json.load(gzip.open(check.here/(tag+".gz")))
        keys = [k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        grouped = 0
        for key in keys:
            _,z,l,u,d,e,f,order = key
            full += octets.compare(z,l,u,(d,e,f),(*code,tag))
            _,group = check.first.request(key,code,"333T")
            assert group == (z==1 and 2000<=7*(1000-e))
            grouped += group
        expected.append((tag,len(keys),grouped))
        print(tag,nominal[tag],len(keys),sum(k[2]==4 for k in keys),grouped)
    print("projected residues",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        rows = [s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n),int(g)) for t,n,g,a,b,c in rows]
        assert all(int(a)+int(b)==int(c)>0 for t,n,g,a,b,c in rows)
        print(mode,"minimum",*min((int(r[-1]),r[0]) for r in rows))
    print("PASS")


if __name__=="__main__":
    run()
