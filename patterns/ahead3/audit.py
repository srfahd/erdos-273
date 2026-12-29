"""Independent case, fee, projection, physical and transcript checks."""

from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import gcd,lcm,ceil
from types import SimpleNamespace
import gzip
import json

import check
from common555D.audit import split
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def placements():
    nominal = Counter()
    for (tag,branch,y),n in split().items():
        if tag=="R":
            continue
        j = int(y!=0)
        code, = [c for c in check.variants(tag) if c[12]==j]
        assert code[11]==tag
        assert branch==code[10] or (tag in ("S","L") and branch==5)
        nominal[tag,j] += n
    assert sum(nominal.values())==45756
    assert set(nominal)=={(t,c[12]) for t in check.names for c in check.variants(t)}
    # Permute the two thirds not carrying 126. Then exchange ninths
    # inside each third without changing any specified ternary prefix.
    for y in range(9):
        order = [0,2,1] if y%3==2 else [0,1,2]
        image = [order[t%3]+3*((t//3-y//3)%3) for t in range(9)]
        assert sorted(image)==list(range(9)) and image[y]==int(y%3!=0)
        assert all((v%3==0)==(k%3==0) for k,v in enumerate(image))
    return nominal


def addresses(code,cut):
    s,h,p,branch,tag,y = code[7:]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2*p)}
    regions = {30:{0},42:{4},60:{4},66:{4},150:{0},210:{4}}
    if branch:
        binary[250] = (2,int(branch==1))
    if branch>=2:
        regions[126] = {4} if branch>=3 else set(range(6))-{4}
    if branch>=3:
        regions[198] = {4} if branch>=4 else set(range(6))-{4}
    if tag in ("S","L"):
        regions[270] = {1,3,5} if tag=="S" else {4}
    if cut[-1]=="D":
        binary[256] = (2,0)
    labels = set(check.core.mixed) | set(check.core.domain(cut)[0][1])
    assert not labels.intersection((96,108,162,192,486))
    assert (256 in labels)==(cut[-1]=="D")
    assert set(binary) | set(regions) <= labels
    count = 0
    for m in sorted(labels):
        g = gcd(144,m)
        d,a = binary.get(m,(1,0))
        choices = regions.get(m,range(6))
        expected = {x%g for x in range(a,144,d) if x%6 in choices}
        assert expected=={r for r in range(g) if check.core.allowed(m,r,code,None,cut)}
        count += g
    return count


@cache
def geometry(z,l,u,cut):
    shape,fees = check.core.geometry(z,l,u,cut)
    k = int(cut=="335T")
    if z<2:
        widths = (256>>l,)*81
    else:
        assert l==1 and u==0
        if z==3:
            widths = (48-k,)*(15-int(cut[2]=="3"))+(16-k,)*27
        else:
            assert z==5
            widths = (36-k,)*(54-int(cut[2]=="5"))
    assert shape==(widths,5)
    assert set(fees)==set(check.core.domain("333T")[0][1])|({256} if not k else set())
    for m,fee in fees.items():
        n = sum(min(w,256//gcd(256,m)) for w in widths[:243//gcd(243,m)])
        assert fee==ceil(Q(n*10**16,lcm(256*243,m)))


@cache
def counts(z,t,j,params):
    s,h,p,branch,tag,u = params
    coords = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
              60:(2*h,1),66:(0,1),70:(0,0),100:(2*p,0),150:(0,0),210:(0,1)}
    if branch>=2:
        coords[250]=(0,0)
    if branch>=3:
        coords[126]=(0,1)
    if tag=="L":
        coords[270]=(0,1+3*u)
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
    nominal = placements()
    assert check.cuts==("333D","335D","335T")
    assert check.replaced | check.secondary =={p.stem for p in check.here.glob("*.gz")}
    print("outside R",sum(nominal.values()),"per geometry")
    octets.check = SimpleNamespace(prev=check.prev.prev,envelope=check.envelope)
    octets.counts = counts
    stats = Counter()
    expected = []
    print("case ninth placements")
    for tag in check.names:
        for code in check.variants(tag):
            y = code[12]
            print(tag,y,nominal[tag,y])
            for cut in check.cuts:
                stats["projections"] += addresses(code,cut)
                path = check.source(tag,cut)
                cert = json.load(gzip.open(path))
                keys = [k for k,v in cert if k[0]=="p"]
                grouped = 0
                for key in keys:
                    _,z,l,u,d,e,f,order = key
                    geometry(z,l,u,cut)
                    stats["physical"] += octets.compare(z,l,u,(d,e,f),(*code,code[7:]))
                    _,group = check.first.request(key,code,cut)
                    assert group == (z==1 and 2000<=7*(1000-e))
                    grouped += group
                    stats["depth4"] += int(l==4)
                stats["grouped"] += grouped
                stats["tests"] += len(keys)
                expected.append((tag,y,cut,len(keys),grouped))
    print("stats",sorted(stats.items()))
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        rows = [s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(y),c,int(n),int(g)) for t,y,c,n,g,a,b,r in rows]
        assert all(int(a)+int(b)==int(r)>0 for t,y,c,n,g,a,b,r in rows)
        for cut in check.cuts:
            print(mode,cut,"minimum",*min((int(r[-1]),r[0],r[1]) for r in rows if r[2]==cut))
    print("PASS")


if __name__=="__main__":
    run()
