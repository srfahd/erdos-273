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
from octQ0 import audit as octets

if not __debug__:
    raise RuntimeError("Enable assertions")


def directions(code,cut):
    tag,sub=code[-1].split('-')
    s,h,p=map(int,tag)
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2*p)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    zones[270]={0}
    if sub=="S":
        binary[112]=(2,1)
    if sub.startswith("H"):
        binary[112]=(16,2*int(sub[1]))
    if sub.startswith("Q"):
        binary[112]=(16,0 if s else 4)
        binary[88]=(8,2*int(sub[1]))
    labels = set(check.core.mixed) | set(check.core.domain(cut)[0][1])
    assert not labels.intersection((96,108,162,192,256,486))
    assert set(binary) | set(zones) <= labels
    total=0
    for m in sorted(labels):
        g = gcd(144,m)
        d,a = binary.get(m,(1,0))
        expected = {x%g for x in range(a,144,d) if x%6 in zones.get(m,range(6))}
        assert expected=={i for i in range(g) if check.allowed(m,i,code,None,cut)}
        total += g
    return total


@cache
def counts(z,t,j,key):
    tag,sub=key.split("-")
    s,h,p=map(int,tag)
    dest = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),100:(2*p,0),126:(0,1),150:(0,0)}
    dest[270]=(0,0)
    if sub.startswith("H"):
        dest[112]=(2*int(sub[1]),0)
    if sub.startswith("Q"):
        dest[112]=(0 if s else 4,0)
        dest[88]=(2*int(sub[1]),0)
    active = {m for m,(x,y) in dest.items()
              if (2*t-x)%gcd(m,32)==0 and (3*j+z-y)%gcd(m,27)==0}
    low = [gcd(385**3,m) for m in active]
    assert set(low)<={5,25,125,7,11}
    row = sum(1000//w for w in low if w%5==0),low.count(7),low.count(11)
    assert row==check.position(z,t,j,0,(key,))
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
    assert check.d.cell(z,caps,a,b,c)==(
        1-U,tuple(widths[k] for k in octets.bits),pure,Q())
    return 1-U,widths,pure,Q()


def geometry(z,l,u):
    shape,_=check.core.geometry(z,l,u,cut)
    k = int(cut=="553T")
    if z<2:
        assert shape==((256>>l,)*81,5)
    elif z==3:
        assert shape==((35,)*(27-k)+(3,)*27,5)
    else:
        assert z==5 and shape==((47,)*(41+k),5)


def verify_overlap(tag,keys):
    s,h,p = map(int,tag[:3] if tag[0].isnumeric() else "111")
    if s!=h:
        assert not check.t.overlap(tag[:3]+"-R",keys)
        return
    fine = 1000//gcd(150,125)+(s==p)*(1000//gcd(100,125))
    A,B = Q(),Q()
    for (_,z,l,u,d,e,f,order),v in keys:
        for i in range(8):
            if z or i%2**(l-1)!=u or i%2!=h:
                continue
            assert counts(0,i,0,tag)[0]==fine+(1000 if i%4==s else 800)
            amount=Q(v,432*(1000-d))
            if i%4==s:
                A += amount
            else:
                B += amount
    assert min(200*A,fine*(A+B),9*fine*A)==check.t.overlap(tag[:3]+"-R",keys)


def classify(name,x,y):
    # All four positions in each half, allowing a swap of the two
    # quarters only in the half away from 40, then any sibling exchanges.
    s,h,p = map(int,name)
    candidates = []
    for flip in range(2):
        for pair in product(range(2),repeat=4):
            def perm(a):
                if a%2:
                    return a
                i = a//2
                j = i ^ (2*flip if i%2!=s else 0)
                return 2*(j ^ (4*pair[i%4]))
            assert sorted(map(perm,range(16)))==list(range(16))
            assert all(perm(i)%m==perm(i%m)%m for m in (2,4,8) for i in range(16))
            assert all(perm(i)%4==i%4 for i in range(16))
            assert perm(2*s)%8==2*s
            candidates.append((perm(x)//2,perm(y)%8//2))
    if x%2:
        return "S"
    i,j = min(candidates)
    if i==(0 if s else 2):
        return "Q"+str(j)
    return "H"+str(i)


def run():
    global cut
    check.install()
    octets.geometry = geometry
    octets.check = SimpleNamespace(prev=SimpleNamespace(cell=check.d.marked),
                                   envelope=check.prev.t.envelope)
    octets.counts = counts
    octets.direct = direct
    placements = Counter()
    cut = check.cut
    for name in ("010","011","100","110"):
        for x,y in product(range(16),range(0,8,2)):
            placements[name+"-"+classify(name,x,y)]+=1
    assert set(placements)==set(check.tags)
    assert sum(placements.values())==256
    assert set(check.tags)=={p.stem for p in check.here.glob("*.gz")}
    print("placements",sorted(placements.items()))
    records = Counter()
    locations = full = omissions = grouped = 0
    expected = []
    ordinary = check.first.price
    check.first.price = lambda req:{70:7,210:11,100:22}
    for tag in check.tags:
        code = check.prev.code_for(tag)
        assert code[0]!=code[1] and code[4]==0
        locations += directions(code,cut)
        cert = json.load(gzip.open(check.here/(tag+".gz")))
        keys = [k for k,v in cert if k[0]=="p"]
        verify_overlap(tag,[(k,v) for k,v in cert if k[0]=="p"])
        records.update(k[0] for k,v in cert)
        active = 0
        octets.compare.cache_clear()
        for key in keys:
            _,z,l,u,d,e,f,order = key
            full += octets.compare(z,l,u,(d,e,f),code)
            req = check.d.request(key,code,cut)
            assert req[0]==z and req[1][1]==(z==1 and 2000<=7*(1000-e))
            assert check.d.price(req)=={70:0 if z==0 else 7,210:11,100:22}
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
        assert expected==[(t,int(n),int(g)) for t,n,g,b,v,r in rows]
        assert all(int(b)+int(v)==int(r) for t,n,g,b,v,r in rows)
        margin,tag = min((int(r),t) for t,n,g,b,v,r in rows)
        assert margin>0
        print(mode,margin,tag)
    print("PASS")


if __name__=="__main__":
    run()
