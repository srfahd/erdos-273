"""Independent CRT, compressed-width and union strip checks."""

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
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code):
    tag=code[-1]
    s,h,p=map(int,tag[:3])
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2*p),250:(2,0)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    if tag[3]=="P":
        binary[280]=(2,1)
    elif tag[3]=="D":
        binary[420]=(2,1)
    else:
        binary[270]=(2,1)
        zones[198]={0,1,2,3,5} if tag[3]=="A" else {4}
        if tag[3].isdigit():binary[88]=(8,2*int(tag[3]))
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
    s,h,p=map(int,tag[:3])
    dest = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),100:(2*p,0),126:(0,1),150:(0,0),250:(0,0)}
    if tag[3].isdigit():dest[88]=(2*int(tag[3]),0)
    active = {m for m,(x,y) in dest.items()
              if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low = [gcd(385**3,m) for m in active]
    assert set(low)<={5,25,125,7,11}
    row = sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.position(z,t,j,0,(tag,))
    return row


@cache
def direct(z,caps,entry):
    a,b,c = entry
    v,r,s = (Q(1000,p*(1000-x)) for p,x in zip((5,7,11),caps))
    A = 1-v,1-r,1-s
    U = min(Q(1),5*v*(1-Q(min(a,800),1000)))
    V = min(Q(1),r*(7-b))
    W = min(Q(1),s*(11-c))
    Y = min(Q(1),r*(7-b-1))
    T = min(U,2*v) if z else max(v/5,v-max(0,caps[0]-a)*v/200)
    widths = {}
    for key in octets.bits:
        i,k,m = key
        if not A[0] or not A[1]:
            xy = Q(1)
            if not i and A[0]:
                xy *= (U-v)/A[0]
            if not k and A[1]:
                xy *= (V-r)/A[1]
        elif k:
            xy = Q(1) if i else (U-v)/A[0]
        elif i:
            xy = (V-r)/A[1]
        else:
            xy = max(Q(),(U-v)*(Y-r)+(U-v-T)*(V-Y))/(A[0]*A[1])
        widths[key] = xy if m or not A[2] else xy*(W-s)/A[2]
    pure = ((U-T)*V+T*Y)*W
    assert check.cell(z,caps,a,b,c)==(
        1-U,tuple(widths[k] for k in octets.bits),pure,Q())
    return 1-U,widths,pure,Q()


def strips(key,code,cut="555T"):
    _,z,l,u,d,e,f,order=key
    if z!=1:
        return
    _,_,(plus,plain)=check.request(key,code,cut)
    cap=Q(200,1000-d)
    both=[]
    for q in range(u,8,2**(l-1)):
        mass=1-direct(z,(d,e,f),counts(z,q,0,code[-1]))[0]
        marked=min(2*cap,mass)
        both.append((marked,mass-marked))
    for a in range(l,5):
        seq = sorted(both,reverse=True)
        k=2**(4-a)
        selected=seq[k//2:k]
        p,q=map(octets.mean,zip(*selected))
        assert all(r[a-1]==1-p for r in plus)
        assert all(r[a-1]==q for r in plain)


def geometry(z,l,u):
    shape,_=check.core.geometry(z,l,u,"555T")
    if z<2:
        assert shape==((256>>l,)*81,5)
    elif z==3:
        assert shape==((35,)*27+(3,)*27,5)
    else:
        assert z==5 and shape==((47,)*41,5)


def split():
    counts=Counter()
    for bit,m,row,quarter in product((0,1),(270,280,420),range(6),range(4)):
        s = "P" if m==280 else "D" if m==420 else "A" if row!=4 else "B"
        if bit and s=="B":
            s=str(quarter if quarter%2 else 0)
        tag=f"1{bit}1{s}"
        code=check.code_for(tag)
        assert check.allowed(198,row,code,None,"555T")
        for r in range(gcd(m,144)):
            assert check.allowed(m,r,code,None,"555T")==bool(r%2)
        counts[tag]+=1
    assert set(counts)==set(check.tags)
    print("placements",sorted(counts.items()))
    # Exchange the two even quarters when the quarter of 88 is 2.
    for q in range(8):
        def perm(u):return u if u%2 else u^2
        assert perm(perm(q))==q and perm(q)%2==q%2
        assert (perm(q)%4==1)==(q%4==1)
        assert (perm(q)%4==0)==(q%4==2)
        for k,r in product((1,2,4,8),range(8)):
            assert ((perm(q)-perm(r))%k==0)==((q-r)%k==0)


def run():
    split()
    check.install()
    octets.geometry=geometry
    octets.check=check.t
    octets.counts=counts
    octets.direct=direct
    assert set(check.tags)=={p.stem for p in check.here.glob("*.gz")}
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
