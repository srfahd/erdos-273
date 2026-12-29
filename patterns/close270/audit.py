"""Check the orientation split, all addresses, physical bands and price masks."""

from collections import Counter
from types import SimpleNamespace
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd
import gzip
import json

if __package__:
    from . import check
else:
    import check
from end333T.audit import classify
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-1]
    s,h,p=1,1,1
    sub = tag[1:] if tag[0]=="R" else tag[2:]
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2*p)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    binary[250]=(2,0)
    zones[270]={0} if tag[0]=="R" else {4}
    binary[112]=(2,1) if sub=="S" else (16,0 if sub[0]=="Q" else 2*int(sub[1]))
    if sub[0]=="Q":
        binary[88]=(8,2*int(sub[1]))
    labels = set(check.core.mixed) | set(check.core.domain("555T")[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(zones) <= labels
    total=0
    for m in sorted(labels):
        g = gcd(144,m)
        d,a = binary.get(m,(1,0))
        expected = {x%g for x in range(a,144,d) if x%6 in zones.get(m,range(6))}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,"555T")}
        total += g
    return total


@cache
def counts(z,t,j,tag):
    s,h,p=1,1,1
    sub = tag[1:] if tag[0]=="R" else tag[2:]
    dest = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),100:(2*p,0),126:(0,1),150:(0,0)}
    dest[250]=(0,0)
    dest[270]=(0,0) if tag[0]=="R" else (0,1+3*int(tag[1]))
    if sub[0]=="Q":
        dest[112]=(0,0)
        dest[88]=(2*int(sub[1]),0)
    if sub[0]=="H":
        dest[112]=(2*int(sub[1]),0)
    active = {m for m,(x,y) in dest.items()
              if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low = [gcd(385**3,m) for m in active]
    assert set(low)<={5,25,125,7,11}
    row = sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.position(z,t,j,0,check.code_for(tag)[14:])
    return row


marked = octets.direct


@cache
def direct(z,caps,entry):
    if z:
        return marked(z,caps,entry)
    a,b,c = entry
    gamma = [Q(1000,1000-d) for d in caps]
    v,r,s = (g/p for p,g in zip((5,7,11),gamma))
    U = min(Q(1),5*v*(1-Q(min(a,800),1000)))
    V = min(Q(1),r*(7-b))
    W = min(Q(1),s*(11-c))
    widths = {}
    for key in octets.bits:
        p = Q(1)
        for bit,total,loss in zip(key,(U,V,W),(v,r,s)):
            if not bit and loss<1:
                p *= (total-loss)/(1-loss)
        widths[key] = p
    pure = U*V*W
    assert check.cell(z,caps,a,b,c)==(
        1-U,tuple(widths[k] for k in octets.bits),pure,Q())
    return 1-U,widths,pure,Q()


def geometry(z,l,u):
    shape,_=check.core.geometry(z,l,u,"555T")
    if z<2:
        assert shape==((256>>l,)*81,5)
    elif z==3:
        assert shape==((35,)*27+(3,)*27,5)
    else:
        assert z==5 and shape==((47,)*41,5)


def run():
    check.install()
    octets.geometry = geometry
    octets.check = SimpleNamespace(prev=SimpleNamespace(cell=check.marked),
                                   envelope=check.prev.t.envelope)
    octets.counts = counts
    octets.direct = direct
    placements = Counter()
    for a,b,j,z in product(range(16),range(0,8,2),range(9),range(2)):
        prefix = "R" if z==0 else "L"+str(int(j%3!=0))
        placements[prefix+classify(a,b,0,False)] += 1
    assert sum(placements.values())==1152 and set(placements)==set(check.tags)
    assert {check.source(tag) for tag in check.tags}==set(check.here.glob("*.gz"))
    print("placements",sorted(placements.items()))
    records = Counter()
    locations = full = omissions = grouped = 0
    expected = []
    ordinary = check.first.price
    check.first.price = lambda req:{70:7,210:11,100:22}
    for tag in check.tags:
        code = check.code_for(tag)
        assert (code[0]==code[1] and code[4]==0)==(tag[0]=='R')
        locations += directions(code)
        cert = json.load(gzip.open(check.source(tag)))
        keys = [k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        active = 0
        for key in keys:
            _,z,l,u,d,e,f,order = key
            full += octets.compare(z,l,u,(d,e,f),code)
            req = check.request(key,code,"555T")
            assert req[0]==z and req[1][1]==(z==1 and 2000<=7*(1000-e))
            assert check.price(req)=={70:0 if z==0 else 7,210:11,100:22}
            omissions += int(z==0)
            active += req[1][1]
        grouped += active
        expected.append((tag,len(keys),active))
    check.first.price = ordinary
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("omissions",omissions,"grouped",grouped)
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        rows = [s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n),int(g)) for t,n,g,r in rows]
        margin,tag = min((int(r),t) for t,n,g,r in rows)
        assert margin>0
        print(mode,margin,tag)
    print("PASS")


if __name__=="__main__":
    run()
