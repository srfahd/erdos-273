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
    tag,where=code[-1].split('-')
    s,h,p=map(int,tag[:3] if tag[0].isnumeric() else "111")
    binary = {10:(2,0),22:(2,0),28:(4,0),40:(8,2*s),60:(4,2*h),70:(2,0),
              88:(2,0),100:(4,2*p)}
    zones = {30:{0},42:{4},60:{0},66:{4},126:{4},150:{0},210:{4}}
    if tag=="C":
        binary[250]=(2,int(tag=="C"))
    zones[270]={0} if where=="R" else {4}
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
    tag,where=key.split("-")
    s,h,p=map(int,tag[:3] if tag[0].isnumeric() else "111")
    dest = {10:(0,0),22:(0,0),28:(0,0),30:(0,0),40:(2*s,0),42:(0,1),
            60:(2*h,0),66:(0,1),100:(2*p,0),126:(0,1),150:(0,0)}
    dest[270]=(0,0 if where=="R" else 1+3*int(where[1]))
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
    if not tag.endswith("-R") or s!=h:
        assert not check.overlap(tag,keys)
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
    assert min(200*A,fine*(A+B),9*fine*A)==check.overlap(tag,keys)


def run():
    global cut
    check.install()
    octets.geometry = geometry
    octets.check = SimpleNamespace(prev=SimpleNamespace(cell=check.d.marked),
                                   envelope=check.prev.t.envelope)
    octets.counts = counts
    octets.direct = direct
    placements = Counter()
    for a,b,h,p,r in product(range(2),range(4),range(2),range(2),range(2)):
        shift, = [i for i in range(4) if (a+i)%2==0 and (b+i)%4<2]
        tag = f"{(b+shift)%4}{(h+shift)%2}{(p+shift)%2}"
        for t,x,y in product(range(3),range(2),range(9)):
            k = 0 if not x else int(t!=y%3)
            assert any((k+w*(t-y))%3==0 for w in (-1,1)) or not x
            where = "L"+str(k) if x else "R"
            if tag=="111" and r:
                placements["555T","C-"+where]+=1
                placements["553T","C-"+where]+=1
            if tag in ("000","001") or (x and tag in ("010","011","100","110")):
                placements["555T",tag+"-"+where]+=1
    assert set(placements)==set(check.cases)
    assert set(check.tags)=={p.stem for p in check.here.glob("*.gz")}
    print("placements",sorted(placements.items()))
    records = Counter()
    locations = full = omissions = grouped = 0
    expected = []
    ordinary = check.first.price
    check.first.price = lambda req:{70:7,210:11,100:22}
    for cut,tag in check.cases:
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
        expected.append((cut,tag,len(keys),active))
    check.first.price = ordinary
    print("projections",locations,"physical cells with multiplicity",full)
    print("records",sorted(records.items()))
    print("omissions",omissions,"grouped",grouped)
    for mode in ("fast","signed"):
        path = check.here/(mode+".txt")
        rows = [s.split() for s in path.read_text().splitlines()[1:]]
        assert expected==[(c,t,int(n),int(g)) for c,t,n,g,b,v,r in rows]
        assert all(int(b)+int(v)==int(r) for c,t,n,g,b,v,r in rows)
        margin,geometry_name,tag = min((int(r),c,t) for c,t,n,g,b,v,r in rows)
        assert margin>0
        print(mode,margin,geometry_name,tag)
    print("PASS")


if __name__=="__main__":
    run()
