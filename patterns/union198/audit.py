"""Independent CRT, compressed-width and ninth-strip checks."""

from collections import Counter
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
from union126 import audit as previous
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-1]
    h=int(tag[1])
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2),250:(2,0)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    zones[198] = {0,1,2,3,5}
    if len(tag)>4:binary[88]=(8,2*int(tag[-1]))
    if tag[3]=="L":zones[270]={0}
    if tag[3] in "BC":zones[270]={4}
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
    h=int(tag[1])
    dest = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2,0),42:(0,1),
            60:(2*h,0),66:(0,1),100:(2,0),126:(0,1),150:(0,0),250:(0,0)}
    if len(tag)>4:dest[88]=(2*int(tag[-1]),0)
    if tag[3] in "LBC":
        dest[270] = (0,{"L":0,"B":1,"C":4}[tag[3]])
    active = {m for m,(x,y) in dest.items()
              if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low = [gcd(385**3,m) for m in active]
    assert set(low)<={5,25,125,7,11}
    row = sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.position(z,t,j,0,(tag,))
    return row


@cache
def direct(z,caps,entry):
    H,widths,pure,_=previous.direct(z,caps,entry)
    surplus=Q()
    assert check.cell(z,caps,*entry)[3]==surplus
    return H,widths,pure,surplus


def strips(key,code):
    _,z,l,u,d,e,f,order=key
    if z!=1:
        return
    _,_,(plus,plain)=check.request(key,code,check.cut)
    cap=Q(200,1000-d)
    rows=[]
    for j in range(9):
        row=[]
        for q in range(u,8,2**(l-1)):
            mass=1-direct(z,(d,e,f),counts(z,q,j,code[-1]))[0]
            marked=min(2*cap,mass)
            row.append((marked-cap,mass-marked))
        rows.append(sorted(row,reverse=True))
    for a in range(l,5):
        k=2**(4-a)
        selected=[row[k//2:k] for row in rows]
        for j in range(len(selected[0])):
            col=sorted((r[j] for r in selected),reverse=True)
            assert col[0]==col[2]
        for b in (0,1):
            values=[]
            for col in zip(*selected):
                terms=sorted(col,reverse=True)
                values.extend(terms[3:] if b else terms[:3])
            p,q=map(octets.mean,zip(*values))
            assert plus[b][a-1]==1-cap-p
            assert plain[b][a-1]==q


def cases():
    codes=Counter()
    for bit,zone,row,quarter in product((0,1),(0,4),range(9),range(4)):
        s = "L" if zone==0 else "C" if row%3 else "B"
        if not bit and s=="L":
            s += str(quarter if quarter%2 else 0)
        tag=f"1{bit}1{s}"
        code=check.code_for(tag)
        assert check.allowed(270,zone,code,None,check.cut)
        q=quarter if quarter!=2 else 0
        assert check.allowed(88,2*q,code,None,check.cut)
        assert code[4:7]==(0,0,0)
        assert (code[0]==code[1])==(bit and zone==0)
        codes[tag]+=1
    assert set(codes)==set(check.tags)
    print("placements",sorted(codes.items()))


def overlap(cert):
    P=[Q() for i in range(8)]
    weight=0
    for key,v in cert:
        if key[0]!='p':continue
        _,z,l,u,d,e,f,order=key
        weight+=v
        if z==0:
            for i in range(8):
                if (i-u)%2**(l-1)==0:P[i]+=Q(v,432*(1000-d))
    A,B=P[1]+P[5],P[3]+P[7]
    added=88*A+min(112*A,88*B)
    # Repeated row, or x units of the 88 on the row of 40.
    exact=min([200*A]+[(88+8*x)*A+(88-x)*B for x in range(89)])
    assert added==exact
    print("111L overlap floor",added*10**15//weight)


def run():
    check.install()
    octets.geometry=previous.geometry
    octets.check=check.t
    octets.counts=counts
    octets.direct=direct
    assert set(check.tags)=={p.stem for p in check.here.glob("*.gz")}
    cases()
    records=Counter()
    locations=full=0
    expected=[]
    for tag in check.tags:
        code = check.code_for(tag)
        locations += directions(code)
        cert = json.load(gzip.open(check.here/(tag+".gz")))
        keys = [k for k,v in cert if k[0]=="p"]
        records.update(k[0] for k,v in cert)
        for key in keys:
            _,z,l,u,d,e,f,order = key
            full += octets.compare(z,l,u,(d,e,f),code)
            strips(key,code)
        if tag=="111L":
            overlap(cert)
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
