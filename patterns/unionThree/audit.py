"""Independent address and strip checks across all three targets."""

from collections import Counter
from itertools import product
from math import gcd
import gzip
import json

if __package__:
    from . import check
else:
    import check
from union198 import audit as previous
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-1]
    h=int(tag[1])
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2),250:(2,0),280:(2,0)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},198:{4},210:{4}}
    zones[code[7]] = {0,1,2,3,5}
    if len(tag)>4:binary[88]=(8,2*int(tag[-1]))
    zones[270]={0} if tag[3]=="L" else {4}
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


def cases():
    codes=Counter()
    for bit,zone,row,quarter,m in product((0,1),(0,4),range(9),range(4),(330,378,396)):
        s = "L" if zone==0 else "C" if row%3 else "B"
        if not bit and s=="L":
            s += str(quarter if quarter%2 else 0)
        tag=f"1{bit}1{s}-{m}"
        code=check.code_for(tag)
        assert code[7]==m
        assert check.allowed(270,zone,code,None,check.cut)
        q=quarter if quarter!=2 else 0
        assert check.allowed(88,2*q,code,None,check.cut)
        assert code[4:7]==(0,0,0)
        assert (code[0]==code[1])==(bit and zone==0)
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sum(codes.values()),"cases",len(codes))


def run():
    check.install()
    octets.geometry=previous.previous.geometry
    octets.check=check.t
    octets.counts=previous.counts
    octets.direct=previous.direct
    files=list(check.here.glob("*.gz"))
    assert len(files)==18 and set(files)=={check.source(t) for t in check.tags}
    cases()
    records=Counter()
    locations=full=0
    expected=[]
    for tag in check.tags:
        code = check.code_for(tag)
        locations += directions(code)
        cert = json.load(gzip.open(check.source(tag)))
        keys = [k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order = key
            full += octets.compare(z,l,u,(d,e,f),code)
            previous.strips(key,code)
        if code[-1]=="111L":
            previous.overlap(cert)
        expected.append((tag,len(keys)))
        print(tag,len(keys),sum(k[1]==1 for k in keys))
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    for mode in ("fast","signed"):
        path=check.here/(mode+".txt")
        rows=[s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(t,int(n)) for t,n,r in rows]
        print(mode,min((int(r),t) for t,n,r in rows))
        assert all(int(r)>0 for t,n,r in rows)
    print("PASS")


if __name__=="__main__":
    run()
